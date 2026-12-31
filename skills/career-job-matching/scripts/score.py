#!/usr/bin/env python3
"""Compute two evidence-weighted score ranges; never infers a job or candidate fact."""
import argparse,json,math
from pathlib import Path

def number(x):
    return type(x) in (int,float) and math.isfinite(x)
def axis(data):
    if not isinstance(data,dict):
        raise ValueError("Axis must be object")
    w=data.get("weights"); r=data.get("ratings")
    if not isinstance(w,dict) or not isinstance(r,dict) or not w or set(w)!=set(r):
        raise ValueError("Weights and ratings must have identical nonempty keys")
    if any(not isinstance(k,str) or not k.strip() or not number(v) or not 0<=v<=100 for k,v in w.items()):
        raise ValueError("Weights must be finite numbers 0 to 100")
    total=sum(w.values())
    if total<=0:raise ValueError("Weight total must be positive")
    lower=known=0
    for k,weight in w.items():
        e=r[k]
        if not isinstance(e,dict) or "rating" not in e or not isinstance(e.get("evidence"),str) or not e["evidence"].strip():
            raise ValueError("Rating and evidence/unknown explanation required")
        x=e["rating"]
        if x is None:continue
        if not number(x) or x not in (0,0.5,1):raise ValueError("Rating must be 0, 0.5, 1 or null")
        known+=weight
        lower+=weight*x
    l=100*lower/total;cov=100*known/total;u=l+100-cov
    return {"lower":round(l,6),"upper":round(u,6),"known_coverage":round(cov,6)}

def band(v):
    return "high" if v>=85 else "promising" if v>=70 else "opportunistic" if v>=55 else "lower"

def evaluate(data):
    if type(data.get("jd_complete")) is not bool:raise ValueError("jd_complete must be boolean")
    gates=data.get("gates")
    if not isinstance(gates,list):raise ValueError("gates must be list")
    ids=set()
    for g in gates:
        if not isinstance(g,dict) or g.get("status") not in ("met","unmet","unknown"):
            raise ValueError("Invalid gate status")
        i=g.get("id")
        if not isinstance(i,str) or not i.strip() or i in ids:raise ValueError("Invalid or duplicate gate ID")
        ids.add(i)
        if not isinstance(g.get("evidence"),str) or not g["evidence"].strip():raise ValueError("Gate evidence required")
    axes=data.get("axes")
    if not isinstance(axes,dict) or set(axes)!={"ability","preference"}:raise ValueError("Provide both axes")
    a=axis(axes["ability"]);p=axis(axes["preference"])
    status="blocked" if any(g["status"]=="unmet" for g in gates) else "clarify_first" if not data["jd_complete"] or any(g["status"]=="unknown" for g in gates) else "no_identified_unmet_gate"
    b=band(a["lower"]) if a["known_coverage"]>=80 and band(a["lower"])==band(a["upper"]) else None
    return {"ability":a,"preference":p,"eligibility":status,"advisory_ability_band":b,
            "recommendation":status if status!="no_identified_unmet_gate" else "review_tradeoffs"}

def main():
    p=argparse.ArgumentParser();p.add_argument("input",type=Path);a=p.parse_args()
    try:print(json.dumps(evaluate(json.loads(a.input.read_text(encoding="utf-8"))),indent=2))
    except (OSError,ValueError,TypeError,KeyError):p.error("Invalid evaluation input; check template, both weights, ratings and gates")
if __name__=="__main__":main()
