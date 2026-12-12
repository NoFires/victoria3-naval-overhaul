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
            result = any(tests) if key in ("OR", "NOR") else all(tests)
            return not result if key.startswith("N") else result
        if key == "any_in_list":
            checks = {k: v for k, v in value.items() if k != "variable"}
            return any(matches("AND", checks, sea) for sea in scope.get(value["variable"], []))
        if key in ("has_variable", "has_global_variable", "has_variable_list",
                   "has_modifier", "has_technology_researched"):
            return value in scope
        if key == "exists":
            return value.removeprefix("var:") in scope
        if key == "has_war_with":
            return scope[value.removeprefix("var:")] == scope.get("enemy")
        if key in ("has_law_or_variant", "has_strategy"):
            return scope.get(key) == value
        actual = scope[key.removeprefix("var:").removeprefix("global_var:")]
        if isinstance(value, dict):
            compare = {"<": operator.lt, ">=": operator.ge}[value["_op"]]
            return compare(actual, value["_val"])
        if value == "prev":
            value = country["tag"]
        elif isinstance(value, str) and value.startswith("prev.var:"):
            value = country[value.removeprefix("prev.var:")]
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
            else:
                total = {"add": operator.add, "subtract": operator.sub,
                         "multiply": operator.mul, "min": max}[op](total, arg)
        return total

    return apply(rule)


class NavalAI(unittest.TestCase):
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
            self.assertEqual(score(rule, nte_global_over_limit_flag=1, **treaty), base * 0.15)
        escort = CATEGORIES["ai_ship_category_torpedo_craft"]
        treaty.update(mnms_active=1, nte_global_near_limit_flag=1)
        self.assertEqual(score(escort, mnms_home_waters_threatened=1, **treaty), score(escort, **treaty) + 8)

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

    def test_crisis_reserves(self):
        supply = STRATEGY["wanted_num_supply_ships"]
        crisis = dict(overhaul_ai_wanted_supply_ships=150, naval_arms_race_rival="FRA", in_default=True)
        self.assertEqual(score(BUDGET, **crisis, is_at_war=True, enemy="FRA"), 0)
        self.assertGreater(score(DETENTE, **crisis), 5)
        self.assertLess(score(supply, **crisis), 150)
        self.assertGreaterEqual(score(supply, **crisis), 100)
        self.assertEqual(score(supply, **crisis, is_at_war=True), 150)
        self.assertEqual(score(supply, **crisis, mnms_active=1, mnms_home_waters_threatened=1), 150)


if __name__ == "__main__":
    unittest.main()
