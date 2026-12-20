"""Offline scenarios for the actual Iron & Steam AI weights."""

import operator
import re
import unittest

from sim_overhaul import MOD_DIR, _as_list, parse_clausewitz


def script(path):
    text = (MOD_DIR / "common" / path).read_text(encoding="utf-8-sig")
    # Keep adjacent if / else_if chains in source order through the simulator's dict parser.
    text = re.sub(r"\b(if|else_if)(?=\s*=)", lambda m: f"{m[0]}@{m.start()}", text)
    return parse_clausewitz(text)


STRATEGY = script("ai_strategies/zz_naval_overhaul_strategy.txt")["INJECT:ai_strategy_default"]
CATEGORIES = STRATEGY["ai_ship_category_weights"]
BUTTONS = script("scripted_buttons/01_naval_arms_race_buttons.txt")
BUDGET = BUTTONS["naval_arms_race_emergency_budget_btn"]["ai_chance"]
DETENTE = BUTTONS["naval_arms_race_diplomatic_inquiry_btn"]["ai_chance"]


def score(rule, **scenario):
    """Replay just the country checks and arithmetic used by these decisions."""
    country = dict(is_at_war=False, scaled_debt=0, in_default=False, infamy=0)
    country.update(scenario)

    def matches(key, value, scope):
        if key in ("AND", "OR", "NAND", "NOR", "NOT"):
            tests = (matches(k, v, scope) for k, vs in value.items() for v in _as_list(vs))
            result = any(tests) if key in ("OR", "NOR", "NOT") else all(tests)
            return not result if key.startswith("N") else result
        if key in ("any_scope_treaty", "any_scope_article", "any_scope_ship"):
            return any(matches("AND", value, entry) for entry in scope.get(key, []))
        if key == "input_ship" and value["_op"] == "?=":
            return key in scope and matches("AND", value["_val"], scope[key])
        if key == "any_in_list":
            checks = {k: v for k, v in value.items() if k != "variable"}
            return any(matches("AND", checks, sea) for sea in scope.get(value["variable"], []))
        if key in ("has_variable", "has_global_variable", "has_variable_list",
                   "has_modifier", "has_technology_researched"):
            return value in scope
        if key == "is_country_alive":
            return scope.get("is_country_alive", True) == (value == "yes" or value is True)
        if key == "exists":
            return value.removeprefix("var:") in scope
        if key == "has_war_with":
            return scope[value.removeprefix("var:")] == scope.get("enemy")
        if key in ("has_law_or_variant", "has_strategy"):
            return scope.get(key) == value
        var_name = key.removeprefix("var:").removeprefix("global_var:")
        if isinstance(value, dict) and value["_op"] == "?=":
            if var_name not in scope or scope[var_name] is None:
                return False
            actual, value = scope[var_name], value["_val"]
        else:
            actual = scope[var_name]
            if isinstance(value, dict):
                compare = {"<": operator.lt, ">=": operator.ge}[value["_op"]]
                return compare(actual, value["_val"])
        if value == "prev":
            value = country["tag"]
        elif isinstance(value, str) and value.startswith("prev.var:"):
            value = country.get(value.removeprefix("prev.var:"))
        return actual == value

    def apply(block, total=0):
        for key, arg in block.items():
            op = key.split("@")[0]
            if op == "limit":
                continue
            if op in ("if", "else_if", "else"):
                if op == "if":
                    taken = False
                if not taken and matches("AND", arg.get("limit", {}), country):
                    total = apply(arg, total)
                    taken = True
            elif op == "value":
                total = country[arg] if isinstance(arg, str) else arg
            elif op == "round":
                total = int(total + 0.5)
            elif op == "floor":
                total = int(total)
            else:
                val = apply(arg) if isinstance(arg, dict) else (country[arg] if isinstance(arg, str) else arg)
                total = {"add": operator.add, "subtract": operator.sub,
                         "multiply": operator.mul, "divide": operator.truediv,
                         "min": max, "max": min}[op](total, val)
        return total

    return apply(rule)


class NavalAI(unittest.TestCase):
    def test_legacy_coast_without_an_active_navy_law(self):
        pulse = script("on_actions/01_naval_overhaul_on_actions.txt")["naval_overhaul_on_monthly_pulse_country"]
        repairs = [v for k, v in pulse["effect"].items() if k.startswith("if@") and "activate_law" in v]
        self.assertEqual(len(repairs), 1)
        self.assertEqual(repairs[0]["activate_law"], "law_type:law_merchant_navy")
        rule = {"if": {"limit": repairs[0]["limit"], "add": 1}}
        coast = dict(is_player=False, has_port_country=True, is_country_type="recognized")
        self.assertEqual(score(rule, **coast), 1)
        for state in ({"is_player": True}, {"has_port_country": False}, {"is_country_type": "decentralized"},
                      {"currently_enacting_law": "law_diplomatic_navy"},
                      {"active_law:lawgroup_navy_model": "law_merchant_navy"},
                      {"active_law:lawgroup_navy_model": "law_custom_navy"}):
            with self.subTest(state=state):
                self.assertEqual(score(rule, **(coast | state)), 0)

    def test_legacy_retirement_respects_fleet_transfers(self):
        ships = script("ship_types/00_ship_types.txt")
        name = "overhaul_can_retire_ship_class"
        source = (MOD_DIR / "common/scripted_triggers/overhaul_ship_triggers.txt").read_text(encoding="utf-8-sig")
        effects_text = (MOD_DIR / "common/scripted_effects/overhaul_ship_effects.txt").read_text(encoding="utf-8-sig")
        on_actions_text = (MOD_DIR / "common/on_actions/01_naval_overhaul_on_actions.txt").read_text(encoding="utf-8-sig")
        self.assertIn("overhaul_sync_exported_ship_buyers = yes", on_actions_text)
        expected_hulls = (
            ("ship_type_ship_of_the_line", "overhaul_exported_ship_of_the_line_buyers"),
            ("ship_type_monitor", "overhaul_exported_monitor_buyers"),
            ("ship_type_early_ironclad", "overhaul_exported_early_ironclad_buyers"),
            ("ship_type_coastal_defense_ship", "overhaul_exported_coastal_defense_ship_buyers"),
            ("ship_type_modern_ironclad", "overhaul_exported_modern_ironclad_buyers"),
            ("ship_type_pre_dreadnought", "overhaul_exported_pre_dreadnought_buyers"),
            ("ship_type_dreadnought", "overhaul_exported_dreadnought_buyers"),
            ("ship_type_frigate", "overhaul_exported_frigate_buyers"),
            ("ship_type_iron_frigate", "overhaul_exported_iron_frigate_buyers"),
            ("ship_type_early_troop_ship", "overhaul_exported_early_troop_ship_buyers"),
            ("ship_type_protected_cruiser", "overhaul_exported_protected_cruiser_buyers"),
            ("ship_type_armored_cruiser", "overhaul_exported_armored_cruiser_buyers"),
            ("ship_type_seaplane_tender", "overhaul_exported_seaplane_tender_buyers"),
            ("ship_type_torpedo_boat", "overhaul_exported_torpedo_boat_buyers"),
            ("ship_type_torpedo_boat_destroyer", "overhaul_exported_torpedo_boat_destroyer_buyers"),
        )
        # Every ship class with is_obsolete or is_very_obsolete must be covered.
        actual_obsolete = {
            sid for sid, body in ships.items()
            if isinstance(body, dict) and ("is_obsolete" in body or "is_very_obsolete" in body)
        }
        self.assertEqual(actual_obsolete, {h for h, _ in expected_hulls})

        for hull, buyer_list in expected_hulls:
            self.assertIn(f"LIST = {buyer_list}", effects_text)
            self.assertIn(f"has_variable_list = {buyer_list}", effects_text)
            for level in ("is_obsolete", "is_very_obsolete"):
                if level not in ships[hull]:
                    continue
                with self.subTest(hull=hull, level=level):
                    limit = ships[hull][level].copy()
                    args = limit.pop(name)
                    target = args["HULL"]
                    list_name = args["LIST"]
                    self.assertEqual(target, "ship_type:" + hull)
                    self.assertEqual(list_name, buyer_list)
                    expanded = source.replace("$HULL$", target).replace("$LIST$", list_name)
                    trigger_block = parse_clausewitz(expanded)[name]
                    if "OR" in limit:
                        # ship_type_monitor checks either monitor_tech or pre_dreadnought_tech; wrap in AND so dict keys don't collide.
                        tech = "monitor_tech"
                        combined_limit = {"AND": [limit, trigger_block]}
                    else:
                        tech = limit["has_technology_researched"]
                        combined_limit = {**limit, **trigger_block}
                    rule = {"if": {"limit": combined_limit, "add": 1}}
                    ai = dict(is_player=False, is_revolutionary=False, is_secessionist=False)
                    self.assertEqual(score(rule, **ai), 0)
                    ai[tech] = 1
                    self.assertEqual(score(rule, **ai), 1)
                    article = dict(has_type="ship_transfer", input_ship=dict(is_ship_type=target))
                    transfer = dict(any_scope_treaty=[dict(any_scope_article=[article])])
                    # Active treaty, revolutionary/secessionist AI hold retirement; players bypass.
                    for hold in (dict(is_revolutionary=True), dict(is_secessionist=True), transfer):
                        self.assertEqual(score(rule, **(ai | hold)), 0)
                        self.assertEqual(score(rule, **(ai | hold | dict(is_player=True))), 1)
                    # Unrelated treaty article or hull does not hold retirement.
                    article["has_type"] = "alliance"
                    self.assertEqual(score(rule, **ai, **transfer), 1)
                    article["has_type"] = "ship_transfer"
                    article["input_ship"]["is_ship_type"] = "ship_type:ship_type_destroyer"
                    self.assertEqual(score(rule, **ai, **transfer), 1)
                    del article["input_ship"]
                    self.assertEqual(score(rule, **ai, **transfer), 1)
                    # Expired treaty (any_scope_treaty empty): persistent buyer list still protects live sister ships (NAVY-003).
                    alive_buyer = dict(is_country_alive=True, any_scope_ship=[dict(is_ship_type=target)])
                    self.assertEqual(score(rule, **ai, any_scope_treaty=[], **{list_name: [alive_buyer]}), 0)
                    # Chained resale A->B->C: B has no ship left, but B still has a non-empty buyer list for C.
                    resale_buyer = dict(is_country_alive=True, any_scope_ship=[], **{list_name: [alive_buyer]})
                    self.assertEqual(score(rule, **ai, any_scope_treaty=[], **{list_name: [resale_buyer]}), 0)
                    # Protection releases once buyer has no ship & no resale list, or is no longer alive.
                    empty_buyer = dict(is_country_alive=True, any_scope_ship=[])
                    dead_buyer = dict(is_country_alive=False, any_scope_ship=[dict(is_ship_type=target)])
                    self.assertEqual(score(rule, **ai, any_scope_treaty=[], **{list_name: [empty_buyer]}), 1)
                    self.assertEqual(score(rule, **ai, any_scope_treaty=[], **{list_name: [dead_buyer]}), 1)

    def test_home_response(self):
        ai = script("defines/01_naval_overhaul_defines.txt")["NAI"]
        self.assertGreater(ai.get("DEFEND_COAST_SCORE_MULT", 4), 4)
        self.assertGreater(ai.get("FLEET_SEA_PROVINCE_HOME_HQ_SCORE", 0.5), 0.5)
        self.assertTrue(0 < ai.get("NODE_STACKING_PENALTY_MULT", 5) < 5)
        self.assertNotIn("PROJECT_POWER_SCORE_MULT", ai)
        self.assertNotIn("POWER_PROJECTION_ACCEPTABLE_DISTANCE", ai)

    def test_campaign_fleet(self):
        main = CATEGORIES["ai_ship_category_battle_line"]
        law = dict(has_law_or_variant="law_type:law_professional_navy")
        peace = score(main, **law)
        self.assertEqual(score(main, **law, is_at_war=True), peace + 10)
        self.assertEqual(score(main, **law, is_at_war=True, naval_arms_race_rival="FRA"), peace + 10)
        self.assertEqual(score(main, **law, is_at_war=True, in_default=True), peace)
        self.assertEqual(score(main, **law, naval_arms_race_rival="FRA", naval_arms_race_frozen_cd=1), peace)
        screens = CATEGORIES["ai_ship_category_screens"]
        self.assertGreater(score(screens, **law, is_at_war=True), score(screens, **law))

    def test_coastal_and_overseas(self):
        coastal = CATEGORIES["ai_ship_category_coastal_defense"]
        green = dict(has_law_or_variant="law_type:law_jeune_ecole", ironclad_tech=1)
        self.assertEqual(score(coastal, **green, mnms_active=1, mnms_owned_zone_count=2), 10)
        self.assertEqual(score(coastal, **green, pre_dreadnought_tech=1), 0)
        screens = CATEGORIES["ai_ship_category_screens"]
        for strategy in ("ai_strategy_colonial_expansion", "ai_strategy_economic_imperialism"):
            self.assertEqual(score(screens, has_strategy=strategy), score(screens) + 8)
        law = dict(has_law_or_variant="law_type:law_diplomatic_navy", mnms_active=1)
        self.assertEqual(score(screens, **law), score(screens, **law, mnms_owned_zone_count=1))

    def test_legal_limit(self):
        treaty = dict(nte_mod_loaded=1, nte_escalator_clause_active=1, carrier_tech=1,
                      has_law_or_variant="law_type:law_professional_navy")
        for name in ("battle_line", "carriers"):
            rule = CATEGORIES["ai_ship_category_" + name]
            base = score(rule, **treaty)
            self.assertEqual(score(rule, nte_bilateral_restricted_flag=1, **treaty), base)
            self.assertEqual(score(rule, nte_bilateral_near_limit_flag=1, **treaty), base / 2)
            self.assertEqual(score(rule, nte_global_near_limit_flag=1, **treaty), base / 2)
            self.assertEqual(score(rule, nte_country_holiday_accepted=1, **treaty), base * 0.15)
            # Peacetime over-limit or isolated AI must halt new treaty-counted hull construction completely
            self.assertEqual(score(rule, nte_global_over_limit_flag=1, **treaty), 0)
            self.assertEqual(score(rule, nte_bilateral_over_limit_flag=1, **treaty), 0)
            self.assertEqual(score(rule, nte_isolated_sanction_flag=1, **treaty), 0)
            # Wartime shipbuilding remains unrestricted
            self.assertGreater(score(rule, is_at_war=True, nte_global_over_limit_flag=1, **treaty), 0)
            self.assertGreater(score(rule, is_at_war=True, nte_isolated_sanction_flag=1, **treaty), 0)
        screens = CATEGORIES["ai_ship_category_screens"]
        screens_base = score(screens, **treaty)
        self.assertEqual(score(screens, nte_global_over_limit_flag=1, **treaty), 0)
        self.assertEqual(score(screens, nte_bilateral_over_limit_flag=1, **treaty), 0)
        self.assertEqual(score(screens, nte_isolated_sanction_flag=1, **treaty), 0)
        self.assertEqual(score(screens, nte_country_holiday_accepted=1, **treaty), screens_base + 8)
        self.assertGreater(score(screens, is_at_war=True, nte_global_over_limit_flag=1, **treaty), 0)
        coastal = CATEGORIES["ai_ship_category_coastal_defense"]
        coastal_base = score(coastal, nte_mod_loaded=1, has_law_or_variant="law_type:law_merchant_navy")
        self.assertGreater(coastal_base, 0)
        self.assertEqual(score(coastal, nte_mod_loaded=1, has_law_or_variant="law_type:law_merchant_navy",
                               nte_global_over_limit_flag=1), 0)
        self.assertEqual(score(coastal, nte_mod_loaded=1, has_law_or_variant="law_type:law_merchant_navy",
                               nte_isolated_sanction_flag=1), 0)
        self.assertGreater(score(coastal, nte_mod_loaded=1, has_law_or_variant="law_type:law_merchant_navy",
                                 is_at_war=True, nte_global_over_limit_flag=1), 0)
        escort = CATEGORIES["ai_ship_category_torpedo_craft"]
        transports = CATEGORIES["ai_ship_category_transports"]
        self.assertGreater(score(escort, nte_global_over_limit_flag=1, **treaty), 0)
        self.assertGreater(score(transports, nte_global_over_limit_flag=1, **treaty), 0)
        treaty.update(mnms_active=1, nte_global_near_limit_flag=1)
        self.assertEqual(score(escort, mnms_home_waters_threatened=1, **treaty), score(escort, **treaty) + 8)

    def test_nte_ai_build_stop_parity(self):
        isno_raw = (MOD_DIR / "common" / "ai_strategies" / "zz_naval_overhaul_strategy.txt").read_text(encoding="utf-8-sig")
        self.assertNotRegex(isno_raw, r"\bhas_modifier\s*=\s*nte_")

        nte_path = MOD_DIR.parent / "Naval Treaty Expanded" / "common" / "ai_strategies" / "zz_nte_ai_strategy.txt"
        nte_text = nte_path.read_text(encoding="utf-8-sig")
        nte_text = re.sub(r"\b(if|else_if)(?=\s*=)", lambda m: f"{m[0]}@{m.start()}", nte_text)
        nte_strat = parse_clausewitz(nte_text)["INJECT:ai_strategy_default"]
        wanted = nte_strat["wanted_navy_size"]
        nte_cats = nte_strat["ai_ship_category_weights"]

        # Rich AI over-limit/isolated clamp must hold wanted_navy_size strictly below navy_size at peace
        self.assertEqual(score(wanted, wanted_navy_size_script_value=200, navy_size=80,
                               nte_isolated_sanction_modifier=1), 68)
        self.assertEqual(score(wanted, wanted_navy_size_script_value=200, navy_size=80,
                               nte_global_over_limit_flag=1), 73)
        self.assertEqual(score(wanted, wanted_navy_size_script_value=200, navy_size=80,
                               nte_bilateral_breach_penalty=1), 73)
        # Smaller wanted baseline still applies the 0.60 / 0.72 multiplier when lower than the clamp
        self.assertEqual(score(wanted, wanted_navy_size_script_value=50, navy_size=80,
                               nte_isolated_sanction_modifier=1), 30.0)
        # Wartime expansion stays completely uncapped
        self.assertEqual(score(wanted, is_at_war=True, wanted_navy_size_script_value=200, navy_size=80,
                               nte_isolated_sanction_modifier=1), 200)

        # All 4 treaty-counted categories zero out in NTE when over-limit/breaching/isolated at peace, matching ISNO
        scenario = dict(carrier_tech=1, has_law_or_variant="law_type:law_merchant_navy")
        for cat in ("ai_ship_category_battle_line", "ai_ship_category_coastal_defense",
                    "ai_ship_category_screens", "ai_ship_category_carriers"):
            for flag in ("nte_global_over_limit_flag", "nte_bilateral_over_limit_flag",
                         "nte_isolated_sanction_modifier", "global_naval_limitation_union_penalty",
                         "nte_bilateral_breach_penalty"):
                self.assertEqual(score(nte_cats[cat], **{flag: 1}, **scenario), 0,
                                 f"NTE {cat} did not zero under {flag}")
            self.assertGreater(score(nte_cats[cat], is_at_war=True, nte_isolated_sanction_modifier=1, **scenario), 0)
        # Exempt 0-tonnage categories stay buildable even while isolated
        self.assertGreater(score(nte_cats["ai_ship_category_torpedo_craft"],
                                 nte_isolated_sanction_modifier=1, **scenario), 0)
        self.assertGreater(score(nte_cats["ai_ship_category_transports"],
                                 nte_isolated_sanction_modifier=1, **scenario), 0)

    def test_direct_rival(self):
        race = dict(tag="GBR", naval_arms_race_rival="FRA", mnms_active=1, mnms_fonop_alert_flag=1)
        sea = dict(mnms_owner="GBR", mnms_top_challenger="RUS", mnms_fonop_streak=2)
        race["mnms_owned_seas_list"] = [sea]
        self.assertEqual(score(BUDGET, **race, is_at_war=True, enemy="RUS"), 10)
        sea["mnms_top_challenger"] = "FRA"
        self.assertEqual(score(BUDGET, **race), 25)
        self.assertEqual(score(BUDGET, **race, nte_mod_loaded=1, nte_global_over_limit_flag=1), 0)
        self.assertEqual(score(BUDGET, **race, scaled_debt=0.35), 0)
        sea["mnms_fonop_streak"] = 1
        self.assertEqual(score(BUDGET, **race), 10)
        self.assertEqual(score(BUDGET, **race, is_at_war=True, enemy="FRA"), 30)
        self.assertEqual(score(DETENTE, **race, is_at_war=True, enemy="FRA"), 0)
        self.assertEqual(score(BUDGET), 0)
        self.assertEqual(score(DETENTE), 0)

    def test_supply_tooltip_exposes_actual_demand(self):
        values = script("script_values/zz_naval_overhaul_script_values.txt")
        for language in ("english", "simp_chinese"):
            loc = MOD_DIR / "localization" / language / f"naval_overhaul_supply_cap_l_{language}.yml"
            text = loc.read_text(encoding="utf-8-sig")
            for item in ("fleet_supply_demand", "trade_supply_demand", "army_supply_demand",
                         "patrol_supply_demand", "assigned_supply_demand", "supply_ship_capacity_mult"):
                self.assertIn(f"ScriptValue('overhaul_ai_{item}')", text)
                self.assertIn(f"overhaul_ai_{item}", values)
            self.assertIn("GetSupplyMaintenanceFulfillment", text)

    def test_crisis_reserves(self):
        supply = STRATEGY["wanted_num_supply_ships"]
        crisis = dict(overhaul_ai_wanted_supply_ships=150, naval_arms_race_rival="FRA", in_default=True)
        self.assertEqual(score(BUDGET, **crisis, is_at_war=True, enemy="FRA"), 0)
        self.assertGreater(score(DETENTE, **crisis), 5)
        self.assertLess(score(supply, **crisis), 150)
        self.assertGreaterEqual(score(supply, **crisis), 100)
        self.assertEqual(score(supply, **crisis, is_at_war=True), 150)
        self.assertEqual(score(supply, **crisis, mnms_active=1, mnms_home_waters_threatened=1), 150)

    def test_mnms_home_waters_fleet_projection(self):
        ai = script("defines/01_naval_overhaul_defines.txt")["NAI"]
        self.assertGreaterEqual(ai.get("FLEET_SEA_PROVINCE_HOME_HQ_SCORE", 0.5), 3.0)
        self.assertGreaterEqual(ai.get("FLEET_SEA_PROVINCE_DISTANCE_SCORE", 1.0), 4.0)
        self.assertLess(ai.get("FLEET_SEA_PROVINCE_DISTANCE_SCORE_MAX_DISTANCE", 5000), 5000)
        self.assertNotIn("PROTECT_SUPPLY_SCORE_MULT", ai)
        self.assertNotIn("ESCORT_CONVOYS_ABSOLUTE_LANE_SIZE_FACTOR", ai)

        mnms_dir = MOD_DIR.parent / "Mare Nostrum Maritime Sovereignty"
        vals_text = (mnms_dir / "common" / "script_values" / "mnms_sovereignty_values.txt").read_text(encoding="utf-8-sig")
        vals_text = re.sub(r"\b(if|else_if)(?=\s*=)", lambda m: f"{m[0]}@{m.start()}", vals_text)
        vals = parse_clausewitz(vals_text)

        strat_text = (mnms_dir / "common" / "ai_strategies" / "zz_mnms_ai_strategy.txt").read_text(encoding="utf-8-sig")
        main_missions = parse_clausewitz(strat_text)["INJECT:ai_strategy_default"]["fleet_compositions"]["mnms_main_battle_fleet"]["mission_type_weights"]
        self.assertEqual(main_missions["project_power"], "mnms_ai_main_patrol")
        self.assertEqual(main_missions["protect_supply"], "mnms_ai_main_escort")
        # 1.15.3 rule: literal numeric mission weights must precede named script values.
        seen_named = False
        for k, v in main_missions.items():
            if isinstance(v, str):
                seen_named = True
            else:
                self.assertFalse(seen_named, f"Literal weight {k}={v} appears after a named script value")

        patrol = vals["mnms_ai_main_patrol"]
        escort = vals["mnms_ai_main_escort"]
        sec_proj = vals["mnms_ai_secondary_projection"]
        light_proj = vals["mnms_ai_light_projection"]
        peace_patrol = score(patrol, mnms_in_naval_war=False)
        peace_escort = score(escort, mnms_in_naval_war=False)
        max_light = score(light_proj, has_strategy="ai_strategy_economic_imperialism")
        max_sec = score(sec_proj, has_law_or_variant="law_type:law_diplomatic_navy")
        # Main battle fleet must outbid light/secondary squadrons in greedy peacetime node assignment so the Home Fleet
        # secures home-adjacent sea nodes first, while lighter squadrons fan overseas above FLEET_RECALL_MIN_MISSION_SCORE (0.5).
        self.assertGreater(peace_patrol, max_light)
        self.assertGreater(peace_patrol, max_sec)
        self.assertGreater(score(light_proj), 0.5)
        self.assertGreater(score(patrol, mnms_in_naval_war=False, mnms_home_waters_threatened=1), peace_patrol)
        self.assertGreater(score(patrol, mnms_in_naval_war=False, mnms_show_of_force_surge_flag=1), peace_patrol)
        self.assertGreater(score(escort, mnms_in_naval_war=False, mnms_home_raid_region=1), peace_escort)
        # Wartime battle-line concentration: suppress peacetime patrol & escort during genuine naval wars.
        self.assertEqual(score(patrol, mnms_in_naval_war=True), 0)
        self.assertLess(score(escort, mnms_in_naval_war=True), 0.5)

    def test_nte_punitive_enforcement_ai_gates(self):
        nte_dir = MOD_DIR.parent / "Naval Treaty Expanded"
        trig_text = (nte_dir / "common" / "scripted_triggers" / "nte_gnl_triggers.txt").read_text(encoding="utf-8-sig")
        act_text = (nte_dir / "common" / "diplomatic_actions" / "nte_sanction_actions.txt").read_text(encoding="utf-8-sig")
        evt_text = (nte_dir / "events" / "nte_bilateral_enforcement_events.txt").read_text(encoding="utf-8-sig")
        btn_text = (nte_dir / "common" / "scripted_buttons" / "nte_bilateral_buttons.txt").read_text(encoding="utf-8-sig")

        # Structural wiring across all NTE AI enforcement entry points
        self.assertIn("nte_ai_can_enforce_punitive_play = { TARGET = scope:target_country }", act_text)
        self.assertIn("nte_ai_can_enforce_punitive_play = { TARGET = scope:nte_breaker }", evt_text)
        self.assertIn("has_diplomatic_relevance = scope:nte_breaker", evt_text)
        self.assertIn("nte_ai_has_enforcement_strength_against = { TARGET = var:nte_bilateral_enforcing_target }", btn_text)

        # Replay actual scripted triggers from nte_gnl_triggers.txt with $TARGET$ macro expansion
        ranks = {"minor_power": 3, "major_power": 4, "great_power": 5}
        triggers = parse_clausewitz(trig_text.replace("$TARGET$", "scope:target"))

        def eval_value(expr, actor, target):
            if isinstance(expr, (int, float)):
                return expr
            if isinstance(expr, str):
                if expr.startswith("rank_value:"):
                    return ranks[expr.split(":", 1)[1]]
                if expr.startswith("scope:target."):
                    return target[expr.split(".", 1)[1]]
                return actor[expr]
            val = eval_value(expr["value"], actor, target)
            if "multiply" in expr:
                val *= expr["multiply"]
            return val

        def eval_trigger(block, actor, target, current=None):
            if current is None:
                current = actor
            for k, vs in block.items():
                for v in _as_list(vs):
                    if not eval_single(k, v, actor, target, current):
                        return False
            return True

        def eval_single(k, v, actor, target, current):
            if k in triggers:
                return eval_trigger(triggers[k], actor, target, current)
            if k == "AND":
                return eval_trigger(v, actor, target, current)
            if k == "OR":
                return any(eval_single(ck, cv, actor, target, current) for ck, cvs in v.items() for cv in _as_list(cvs))
            if k in ("NOT", "NOR"):
                return not any(eval_single(ck, cv, actor, target, current) for ck, cvs in v.items() for cv in _as_list(cvs))
            if k == "NAND":
                return not eval_trigger(v, actor, target, current)
            if k == "scope:target":
                return eval_trigger(v, actor, target, target)
            if k == "any_rival_country":
                return target["tag"] in current.get("rivals", set())
            if k == "has_modifier":
                return v in current.get("modifiers", set())
            if k in ("has_variable", "has_global_variable"):
                return v in current.get("vars", {})
            if k == "exists":
                return v.removeprefix("global_var:") in current.get("vars", {})
            if k == "has_military_reach":
                return bool(current.get("has_military_reach", False))
            if k == "has_strategic_adjacency":
                return bool(current.get("has_strategic_adjacency", False))
            if k == "has_strategic_land_adjacency":
                return bool(current.get("has_strategic_land_adjacency", False))
            if k == "has_diplomatic_relevance":
                return bool(current.get("has_diplomatic_relevance", True))
            if k == "has_attitude":
                who = actor if v["who"] == "root" else target
                return v["attitude"] in current.get("attitudes", {}).get(who["tag"], set())
            if k == "relations:root":
                op = {"<": operator.lt, ">=": operator.ge, "<=": operator.le, ">": operator.gt}[v["_op"]]
                return op(current.get("relations_root", 0), v["_val"])
            if isinstance(v, dict) and "_op" in v:
                op_map = {"<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge, "?=": operator.eq}
                lhs_name = k.removeprefix("var:").removeprefix("global_var:")
                lhs = current.get("vars", {}).get(lhs_name) if (k.startswith("var:") or k.startswith("global_var:")) else current.get(lhs_name)
                if v["_op"] == "?=":
                    if lhs is None:
                        return False
                    rhs = actor["tag"] if v["_val"] in ("this", "prev") else target["tag"]
                    return lhs == rhs
                rhs = eval_value(v["_val"], actor, target)
                return op_map[v["_op"]](lhs, rhs)
            if k in ("is_subject", "aggressive_diplomatic_plays_permitted", "is_at_war",
                     "is_diplomatic_play_committed_participant", "in_default", "is_country_alive"):
                return current.get(k) == v
            raise AssertionError(f"Unhandled trigger key in NTE test evaluator: {k}={v}")

        def country(tag, rank, navy, tonnage, naval_pp, army_pp, **extra):
            base = dict(
                tag=tag, country_rank=ranks[rank], navy_size=navy,
                nte_country_cached_effective_tonnage=tonnage,
                nte_diplomatic_naval_strength=tonnage + navy * 3,
                naval_power_projection=naval_pp, army_power_projection=army_pp,
                is_subject=False, aggressive_diplomatic_plays_permitted=True,
                is_at_war=False, is_diplomatic_play_committed_participant=False,
                in_default=False, is_country_alive=True, scaled_debt=0.05, infamy=5,
                has_diplomatic_relevance=True, has_military_reach=True,
                has_strategic_adjacency=False, has_strategic_land_adjacency=False,
                rivals=set(), modifiers=set(), vars={}, attitudes={}, relations_root=0,
            )
            base.update(extra)
            return base

        germany_violator = country(
            "GER", "great_power", navy=110, tonnage=950, naval_pp=2200, army_pp=5000,
            modifiers={"nte_isolated_sanction_modifier"}, relations_root=-60,
        )
        # 1. Weak ~50-ship Ottoman Empire MUST be strictly blocked against strong violator Germany
        ottomans_weak = country(
            "TUR", "major_power", navy=50, tonnage=260, naval_pp=600, army_pp=900,
            rivals={"GER"}, has_strategic_adjacency=True,
        )
        self.assertFalse(eval_single("nte_ai_can_enforce_punitive_play", "yes", ottomans_weak, germany_violator, ottomans_weak))

        # 2. Even if GP #8 with 50 ships vs a 40-ship continental-giant Germany, small army + <70 ships stays blocked
        germany_land_giant = country("GER", "great_power", navy=40, tonnage=260, naval_pp=600, army_pp=5000, relations_root=-60)
        ottomans_gp_edge = country("TUR", "great_power", navy=50, tonnage=280, naval_pp=760, army_pp=700, rivals={"GER"})
        self.assertFalse(eval_single("nte_ai_can_enforce_punitive_play", "yes", ottomans_gp_edge, germany_land_giant, ottomans_gp_edge))

        # 3. Naval superpower Great Britain (island army, overwhelming navy) CAN enforce against Germany
        britain = country(
            "GBR", "great_power", navy=180, tonnage=1600, naval_pp=3600, army_pp=1400,
            rivals={"GER"}, vars={"global_gnl_chair_country": "GBR"},
        )
        self.assertTrue(eval_single("nte_ai_can_enforce_punitive_play", "yes", britain, germany_violator, britain))

        # 4. Land-adjacent peer Great Power France CAN enforce against Germany
        france = country(
            "FRA", "great_power", navy=100, tonnage=900, naval_pp=1900, army_pp=3500,
            has_strategic_adjacency=True, has_strategic_land_adjacency=True, rivals={"GER"},
        )
        self.assertTrue(eval_single("nte_ai_can_enforce_punitive_play", "yes", france, germany_violator, france))

        # 5. Peer GP Treaty Chair (USA) CAN enforce against an isolated Germany with real reach
        usa_chair = country(
            "USA", "great_power", navy=75, tonnage=680, naval_pp=1500, army_pp=2000,
            vars={"global_gnl_chair_country": "USA"},
        )
        self.assertTrue(eval_single("nte_ai_can_enforce_punitive_play", "yes", usa_chair, germany_violator, usa_chair))

        # 6. No military reach and no land border blocks overseas bluffing
        usa_no_reach = country(
            "USA", "great_power", navy=75, tonnage=680, naval_pp=1500, army_pp=2000,
            has_military_reach=False, vars={"global_gnl_chair_country": "USA"},
        )
        self.assertFalse(eval_single("nte_ai_can_enforce_punitive_play", "yes", usa_no_reach, germany_violator, usa_no_reach))

        # 7. Sanctioned pariah or over-indebted AI cannot initiate enforcement plays
        britain_pariah = country(
            "GBR", "great_power", navy=180, tonnage=1600, naval_pp=3600, army_pp=1400,
            rivals={"GER"}, modifiers={"nte_isolated_sanction_modifier"},
        )
        self.assertFalse(eval_single("nte_ai_can_enforce_punitive_play", "yes", britain_pariah, germany_violator, britain_pariah))

        # 8. Directly threatened peer Major Power CAN enforce against a comparable Major Power violator
        peer_violator = country("SPA", "major_power", navy=55, tonnage=400, naval_pp=1000, army_pp=1500, relations_root=-50)
        peer_enforcer = country(
            "ITA", "major_power", navy=60, tonnage=440, naval_pp=1100, army_pp=1400,
            has_strategic_adjacency=True,
        )
        self.assertTrue(eval_single("nte_ai_can_enforce_punitive_play", "yes", peer_enforcer, peer_violator, peer_enforcer))

    def test_recon_and_stealth_rebalance(self):
        from pathlib import Path
        from sim_overhaul import load_vfs_folder

        vanilla = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Victoria 3\game")
        mods = load_vfs_folder([vanilla, MOD_DIR], "common/ship_modifications", [])
        sl = mods["utility_mod_searchlights"]["modifier"]
        rad = mods["utility_mod_fire_control_radar"]["modifier"]
        sea = mods["utility_mod_scouting_seaplane"]["modifier"]
        son = mods["utility_mod_sonar_suite"]["modifier"]
        hyd = mods["utility_mod_hydrophone_array"]["modifier"]
        wir = mods["utility_mod_wireless_hydrography"]["modifier"]
        flg = mods["utility_mod_admiralty_flag_bridge"]["modifier"]
        msw = mods["utility_mod_minesweeping_gear"]["modifier"]
        asw = mods["ship_mod_secondary_asw_depth_charges"]["modifier"]
        cam = mods["utility_mod_camouflage"]["modifier"]
        daz = mods["utility_mod_dazzle_camo"]["modifier"]

        self.assertNotIn("ship_detection_mult", sl)
        self.assertGreater(sl["ship_detection_add"], 0)
        self.assertGreater(sl["ship_visibility_add"], 0)
        # Smaller magnitude penalty offset than radar (-0.30 vs -0.45 -> sl value > rad value)
        self.assertGreater(sl["ship_battle_condition_accuracy_penalty_mult"], rad["ship_battle_condition_accuracy_penalty_mult"])
        self.assertGreater(sea["ship_detection_add"], rad["ship_detection_add"])
        self.assertGreater(rad["ship_detection_add"], son["ship_detection_add"])
        self.assertGreater(son["ship_detection_add"], wir["ship_detection_add"])
        self.assertGreater(wir["ship_detection_add"], hyd["ship_detection_add"])
        self.assertGreater(hyd["ship_detection_add"], sl["ship_detection_add"])
        self.assertEqual(sl["ship_detection_add"], flg["ship_detection_add"])
        self.assertLessEqual(msw["ship_detection_add"], 4)
        self.assertLessEqual(asw["ship_detection_add"], 8)
        self.assertGreater(son["ship_visibility_add"], 0)
        self.assertNotIn("ship_visibility_add", hyd)
        self.assertLess(cam["ship_visibility_mult"], daz["ship_visibility_mult"])
        self.assertLess(daz["ship_suffered_accuracy_mult"], cam["ship_suffered_accuracy_mult"])
        self.assertLess(daz["ship_suffered_crit_chance_mult"], 0)


if __name__ == "__main__":
    unittest.main()
