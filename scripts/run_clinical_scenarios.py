"""
Aahar-Rx End-to-End Scenario Simulator
Validates realistic Indian patient personas against the complete clinical dataset.
Run this script to generate validation evidence for Day 5 submission.
"""

import json
import os
import sys

def run_all_scenarios():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    rules_path = os.path.join(base_dir, "data", "verified_rules.json")

    with open(rules_path, "r", encoding="utf-8") as f:
        rules = json.load(f)

    scenarios = [
        {
            "id": "SCEN-01",
            "persona": "Hypothyroid Patient (Morning Chai)",
            "salt": "Levothyroxine Sodium",
            "foods": ["Morning Masala Chai with Milk", "Biscuits"],
            "expected_severity": "HIGH",
            "expected_high_risk_clash": True,
            "expected_drop_min": 30.0
        },
        {
            "id": "SCEN-02",
            "persona": "Anemic Antenatal Mother (Palak & Chai)",
            "salt": "Ferrous Ascorbate",
            "foods": ["Palak Paneer", "Masala Chai"],
            "expected_severity": "HIGH",
            "expected_high_risk_clash": True,
            "expected_drop_min": 50.0
        },
        {
            "id": "SCEN-03",
            "persona": "Hypertensive Summer Patient (ARB + Potassium)",
            "salt": "Telmisartan",
            "foods": ["Sendha Namak (Low Sodium Salt)", "Coconut Water"],
            "expected_severity": "MODERATE",
            "expected_high_risk_clash": False,
            "expected_drop_min": 0.0
        },
        {
            "id": "SCEN-04",
            "persona": "Winter Saag Anticoagulant Patient (Warfarin)",
            "salt": "Warfarin Sodium",
            "foods": ["Sarson ka Saag", "Green Chutney"],
            "expected_severity": "HIGH",
            "expected_high_risk_clash": True,
            "expected_drop_min": 5.0
        },
        {
            "id": "SCEN-05",
            "persona": "Acute Infection Patient (Fluoroquinolone + Dairy)",
            "salt": "Ciprofloxacin",
            "foods": ["Chaas / Buttermilk", "Dahi"],
            "expected_severity": "HIGH",
            "expected_high_risk_clash": True,
            "expected_drop_min": 45.0
        },
        {
            "id": "SCEN-06",
            "persona": "Hypertensive Citrus Interaction (Amlodipine)",
            "salt": "Amlodipine",
            "foods": ["Mosambi (Sweet Lime) Juice"],
            "expected_severity": "MODERATE",
            "expected_high_risk_clash": False,
            "expected_drop_min": 30.0
        },
        {
            "id": "SCEN-07",
            "persona": "Type 2 Diabetes Meal Timing (Metformin)",
            "salt": "Metformin Hydrochloride",
            "foods": ["Gulab Jamun", "Sweetened Chai"],
            "expected_severity": "MODERATE",
            "expected_high_risk_clash": False,
            "expected_drop_min": 5.0
        },
        {
            "id": "SCEN-08",
            "persona": "Dyslipidemia Evening Snack (Atorvastatin)",
            "salt": "Atorvastatin",
            "foods": ["Pomelo / Concentrated Citrus Juice"],
            "expected_severity": "MODERATE",
            "expected_high_risk_clash": False,
            "expected_drop_min": 20.0
        },
        {
            "id": "SCEN-09",
            "persona": "Safe Meal Control (No False Alarm)",
            "salt": "Levothyroxine Sodium",
            "foods": ["Lukewarm Water with Lemon"],
            "expected_severity": None,
            "expected_high_risk_clash": False,
            "expected_drop_min": 0.0
        }
    ]

    print("=================================================================")
    print("      AAHAR-RX CLINICAL SCENARIOS VALIDATION TEST REPORT         ")
    print("=================================================================\n")

    passed_count = 0

    for sc in scenarios:
        matched_rule = None
        for r in rules:
            if any(sc["salt"].lower() in s.lower() for s in r["active_salts"]):
                # check food
                conflicted = [f for f in sc["foods"] if any(f.lower() in cf.lower() or cf.lower() in f.lower() for cf in r["culprit_indian_foods"])]
                if conflicted:
                    matched_rule = r
                    matched_conflicted_foods = conflicted
                    break

        if sc["expected_severity"] is None:
            if matched_rule is None:
                print(f"[PASS] {sc['id']}: {sc['persona']} (No conflict & no false High-Risk alarm)")
                passed_count += 1
            else:
                print(f"[FAIL] {sc['id']}: Expected no conflict, but matched {matched_rule['rule_id']}\n")
            continue

        if matched_rule:
            severity_ok = (matched_rule["severity"] == sc["expected_severity"])
            high_risk_ok = (bool(matched_rule.get("high_risk_clash")) == sc["expected_high_risk_clash"])
            drop_val = abs(matched_rule["absorption_impact"]["bioavailability_drop_pct"])
            drop_ok = (drop_val >= sc["expected_drop_min"])

            if severity_ok and high_risk_ok and drop_ok:
                print(f"[PASS] {sc['id']}: {sc['persona']}")
                print(f"       Drug Salt     : {sc['salt']}")
                print(f"       Flagged Foods : {matched_conflicted_foods}")
                print(f"       High-Risk     : {matched_rule['high_risk_clash']} (Consult Doctor Trigger)")
                print(f"       Mechanism     : {matched_rule['interaction_type']}")
                print(f"       Drop / Shift  : {matched_rule['absorption_impact']['bioavailability_drop_pct']}% Bioavailability Impact")
                print(f"       Safe Swap     : {matched_rule['ghar_ki_rasoi_swaps'][0]['substitute']}")
                print(f"       Safe Gap      : {matched_rule['safe_time_gap_hours']['before_food_hours']}h before / {matched_rule['safe_time_gap_hours']['after_food_hours']}h after\n")
                passed_count += 1
            else:
                print(f"[FAIL] {sc['id']}: Rule matched but failed validation threshold (severity={severity_ok}, high_risk={high_risk_ok}, drop={drop_ok}).\n")
        else:
            print(f"[FAIL] {sc['id']}: No matching clinical rule found for {sc['salt']} + {sc['foods']}\n")

    pct = (passed_count / len(scenarios)) * 100.0 if scenarios else 0.0
    print(f"Total Scenarios Tested : {len(scenarios)}")
    print(f"Total Scenarios Passed : {passed_count}/{len(scenarios)} ({pct:.0f}% Success Rate)")
    print("=================================================================")
    if passed_count != len(scenarios):
        sys.exit(1)

if __name__ == "__main__":
    run_all_scenarios()
