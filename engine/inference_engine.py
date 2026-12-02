from knowledge_base.rules import RULES

def diagnose(selected_symptoms):
    """Forward Chaining: cocokkan fakta awal dengan semua prasyarat IF."""
    facts = set(selected_symptoms)
    fired_rules = []
    matches = {}

    for rule in RULES:
        if set(rule["if"]).issubset(facts):
            fired_rules.append(rule)
            code = rule["then"]
            matches.setdefault(code, {"code": code, "rules": [], "matched": set()})
            matches[code]["rules"].append(rule["id"])
            matches[code]["matched"].update(rule["if"])

    diagnoses = list(matches.values())
    diagnoses.sort(key=lambda item: (len(item["rules"]), len(item["matched"])), reverse=True)
    for item in diagnoses:
        item["matched"] = sorted(item["matched"])

    return {"diagnoses": diagnoses, "fired_rules": fired_rules, "facts": sorted(facts)}
