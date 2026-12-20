"""Run the extra berths and slipways against the installed building and goods data."""

import re
import unittest

from sim_overhaul import DEFAULT_VANILLA_DIR as GAME, MOD_DIR, load_vfs_folder


def load(folder, roots=(GAME, MOD_DIR)):
    return load_vfs_folder(roots, "common/" + folder, [])


def changes(pm):
    return pm["building_modifiers"]["workforce_scaled"]


def margin(pm, **price_index):
    delta = 0
    for key, amount in changes(pm).items():
        direction, good = re.fullmatch(r"goods_(input|output)_(.+)_add", key).groups()
        price = GOODS[good]["cost"] * price_index.get(good, 1)
        delta += amount * price * (-1 if direction == "input" else 1)
    return delta


GOODS = load("goods")
METHODS = load("production_methods")
GROUPS = load("production_method_groups")
OPTIONS = load("production_methods", (MOD_DIR,))
CAPACITY = "country_ship_construction_add"


class MaritimeIndustryTests(unittest.TestCase):
    def test_injection_preserves_original_buildings_and_methods(self):
        before = load("buildings", (GAME,))
        after = load("buildings")
        for building, group in (("building_port", "pmg_overhaul_berths"),
                                ("building_shipyard", "pmg_overhaul_slipways")):
            original = before[building]
            self.assertEqual(after[building], original | {
                "production_method_groups": original["production_method_groups"] + [group]})
            config = GROUPS[group]
            self.assertEqual(config["ai_selection"], "most_profitable")
            default, *choices = config["production_methods"]
            self.assertEqual(set(METHODS[default]), {"texture", "is_default"})
            self.assertTrue(METHODS[default]["is_default"])
            base = GROUPS[original["production_method_groups"][0]]["production_methods"]
            for name in base:
                enabled = [METHODS[p] for p in choices if name in METHODS[p]["unlocking_production_methods"]]
                if name == "pm_anchorage":
                    self.assertFalse(enabled)
                    continue
                self.assertEqual(len(enabled), 2, name)
                for pm in enabled:
                    for key, delta in changes(pm).items():
                        self.assertGreaterEqual(changes(METHODS[name]).get(key, 0) + delta, 0)
                    if building == "building_shipyard":
                        base_power = METHODS[name]["country_modifiers"]["workforce_scaled"][CAPACITY]
                        self.assertGreater(base_power + pm["country_modifiers"]["workforce_scaled"][CAPACITY], 0)

    def test_foreign_contracts_trade_military_capacity_for_market_hulls(self):
        for good in ("clippers", "steamers"):
            pm = OPTIONS["pm_overhaul_export_" + good]
            self.assertLess(pm["country_modifiers"]["workforce_scaled"][CAPACITY], 0)
            self.assertGreater(changes(pm)[f"goods_output_{good}_add"], 0)
            self.assertEqual(margin(pm), 0)
            self.assertGreater(margin(pm, **{good: 1.25}), 0)
            self.assertLess(margin(pm, **{good: 0.75}), 0)
            packet = OPTIONS["pm_overhaul_packet_" + good]
            self.assertGreater(changes(packet)[f"goods_input_{good}_add"], 0)
            self.assertEqual(margin(packet), 0)
            self.assertGreater(margin(packet, merchant_marine=1.25), 0)
            self.assertLess(margin(packet, **{good: 1.25}), 0)

    def test_tools_are_market_inputs_not_local_unlock_requirements(self):
        for name, pm in OPTIONS.items():
            with self.subTest(method=name):
                self.assertNotIn("tools", pm.get("required_input_goods", ()))

    def test_repair_work_competes_for_tools_and_local_service_demand(self):
        for method in ("pm_overhaul_repair_berths", "pm_overhaul_wooden_docks", "pm_overhaul_steam_docks"):
            pm = OPTIONS[method]
            self.assertEqual(set(pm["country_modifiers"]), {"workforce_scaled"})
            self.assertEqual(set(pm["country_modifiers"]["workforce_scaled"]), {CAPACITY})
            self.assertGreater(pm["country_modifiers"]["workforce_scaled"][CAPACITY], 0)
            self.assertGreater(changes(pm)["goods_input_tools_add"], 0)
            self.assertLess(margin(pm), 0)
            self.assertGreater(margin(pm, services=1.5, tools=0.5), 0)
            self.assertLess(margin(pm, tools=1.5), margin(pm))

    def test_native_icons_and_both_languages(self):
        entries = OPTIONS | load("production_method_groups", (MOD_DIR,))
        self.assertEqual(len(entries), 11)
        for entry in entries.values():
            self.assertTrue((GAME / entry["texture"]).is_file(), entry["texture"])
        for lang in ("english", "simp_chinese"):
            path = MOD_DIR / f"localization/{lang}/naval_overhaul_dockyards_l_{lang}.yml"
            labels = path.read_text(encoding="utf-8-sig")
            self.assertEqual(set(entries), set(re.findall(r"^ (pmg?_\w+):", labels, re.M)))


if __name__ == "__main__":
    unittest.main()
