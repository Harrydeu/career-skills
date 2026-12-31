# Scoring input

Supply user-approved weights (two separate maps), all positive or zero weight keys with matching rating objects, gate records, and completeness. The calculator validates basic shape, aggregates only; the AI or human must extract actual evidence first. Fictional example:

```json
{
 "jd_complete": true,
 "gates": [{"id":"G1","status":"met","evidence":"Fictional job location confirmed"}],
 "axes": {
   "ability": {"weights":{"domain_experience":20,"role_responsibilities":30,"technical_skills":25,"education_credentials":10,"transferable_skills":15},
     "ratings":{"domain_experience":{"rating":1,"evidence":"Fictional relevant experience"},"role_responsibilities":{"rating":0.5,"evidence":"Fictional partial match"},"technical_skills":{"rating":null,"evidence":"No evidence yet"},"education_credentials":{"rating":1,"evidence":"Fictional documented degree"},"transferable_skills":{"rating":1,"evidence":"Fictional communication evidence"}}},
   "preference":{"weights":{"compensation":20,"career_growth":25,"role_interest":20,"work_life":15,"employer":10,"location":10},
     "ratings":{"compensation":{"rating":null,"evidence":"Salary unknown"},"career_growth":{"rating":0.5,"evidence":"Fictional partial match"},"role_interest":{"rating":1,"evidence":"Fictional stated preference"},"work_life":{"rating":null,"evidence":"Schedule unknown"},"employer":{"rating":1,"evidence":"Fictional preferred employer"},"location":{"rating":1,"evidence":"Fictional target city"}}}
 }
}
```

Use actual profile weights, including custom preferred IDs if enabled; do not replace them with example numbers. Return both score intervals and gates, not a single overall percentage. Never publish personal input files.
