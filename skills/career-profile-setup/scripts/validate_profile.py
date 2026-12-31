#!/usr/bin/env python3
"""Validate private profile without printing personal values."""
import argparse,json,math
from pathlib import Path
import jsonschema

SCHEMA=Path(__file__).resolve().parents[1]/"references"/"profile-schema.json"
def validate(profile):
    errors=[]
    def finite(value):
        if type(value) is float: return math.isfinite(value)
        if isinstance(value,dict): return all(finite(v) for v in value.values())
        if isinstance(value,list): return all(finite(v) for v in value)
        return True
    if not finite(profile): return ["Profile contains a non-finite number"]
    validator=jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))
    for err in validator.iter_errors(profile):
        path=".".join(str(p) for p in err.absolute_path) or "<root>"
        errors.append(f"{path}: schema rule {err.validator} failed")
    if errors:
        return errors
    s=profile["preferences"]["salary"]
    if s["min"] is not None and s["max"] is not None and s["min"]>s["max"]:
        errors.append("preferences.salary: min exceeds max")
    if s["minimum_is_hard"] and (s["min"] is None or any(s[k] is None for k in ("currency","period","basis"))):
        errors.append("preferences.salary: hard minimum needs min, currency, period and basis")
    if (s["min"] is not None or s["max"] is not None) and any(s[k] is None for k in ("currency","period","basis")):
        # A partially configured preference is permitted; comparability stays unknown.
        pass
    if profile["learning"]["budget"] is not None and profile["learning"]["budget_currency"] is None:
        errors.append("learning.budget_currency: required when budget supplied")
    b=profile["background"]
    evidence=[x["id"] for k in ("education","experience") for x in b[k]]
    skills=[x["id"] for x in b["skills"]]
    custom=profile["preferences"]["custom"]
    ids=[x["id"] for x in custom]
    if len(evidence)!=len(set(evidence)) or len(skills)!=len(set(skills)) or len(ids)!=len(set(ids)):
        errors.append("IDs must be unique within evidence, skills and custom preferences")
    if any(not set(x["evidence_ids"])<=set(evidence) for x in b["skills"]):
        errors.append("background.skills: evidence ID not found")
    if any(sum(weights.values())<=0 for weights in profile["scoring"].values()):
        errors.append("scoring: each weight map must have a positive total")
    base=json.loads((SCHEMA.parent/"profile-empty.json").read_text(encoding="utf-8"))["scoring"]
    if set(profile["scoring"]["fit_weights"])!=set(base["fit_weights"]):
        errors.append("scoring.fit_weights: unknown category")
    allowed={x["id"] for x in custom if x["importance"]=="preferred"}
    extra=set(profile["scoring"]["preference_weights"])-set(base["preference_weights"])
    if not extra<=allowed:
        errors.append("scoring.preference_weights: custom weights need a preferred custom ID")
    return errors

def main():
    p=argparse.ArgumentParser();p.add_argument("profile",type=Path);a=p.parse_args()
    try: errors=validate(json.loads(a.profile.read_text(encoding="utf-8")))
    except (OSError,ValueError):p.error("Cannot read valid JSON profile")
    if errors:
        for error in errors: print(error)
        raise SystemExit(1)
    print("Profile valid. No personal values printed.")
if __name__=="__main__":main()
