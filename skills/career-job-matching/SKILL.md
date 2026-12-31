---
name: career-job-matching
description: Analyze a user's own suitability for a job description across industries using explicit eligibility gates, evidence-based capability fit and separately configurable work preferences including salary and work conditions. Use for JD analysis, application value or comparative job fit.
---

# Job Matching

Use actual JD text or accessible listing and confirmed current private profile. If missing, ask minimal essentials; title-only analysis is incomplete. Read [matching-rules.md](references/matching-rules.md) and [score-input.md](references/score-input.md).

1. Extract actual responsibilities and requirements with IDs, scope, employer, source/date, eligibility, work base, compensation status and JD completeness. Separate mandatory, preferred and trainable gaps. Trainable mandatory gap still matters.
2. Map JD requirements to relevant evidence; mark met/partial/unmet/unknown, mandatory gates met/unmet/unknown. Add explicitly user-defined hard exclusions/conditions as preference gates; no universal exclusions. Unknown is not failure. Evaluate the user's own choices, never automated hiring selection of others or protected characteristics.
3. Check compensation exactly: compare only comparable currency, period, gross/net and compensation basis (base vs total). Do not silently annualize monthly contracts with unknown months/bonuses or convert currencies without agreed method and reliable rates. No comparable source means unknown; only a confirmed comparable upper bound below the explicit hard minimum is clearly unmet, while an overlapping range is uncertain. Salary preference remains separate from ability.
4. Assign two independent ratings axes: ability fit (evidence vs duties and qualifications) and work preference (actual conditions vs user goals). Use 0, 0.5, 1 or null with evidence; normalize user-approved weights separately. Do not let a preferred company or high compensation inflate ability. Ignore zero-weight categories in scoring; no known positive weight yields full uncertainty. Custom preference IDs require defined preferred criteria. Read exact category definitions and input instructions.
5. Run `python scripts/score.py input.json` from this skill directory, or compute the same weighted bounds transparently when no Python. Hard gate unresolved or unmet overrides recommendation. Explain uncertainty, separate axes, and material gaps; do not claim offer probability or automated employment outcomes.
6. Suggest next steps for the user's decision: clarify ambiguous gates, prepare gaps, adapt CV, compare alternatives. A high fit score never guarantees interview or offer. Do not apply on user's behalf.

Return gate table, requirement matrix, ability range and coverage, preference range and coverage, separate reason for recommendation, factual unknowns and next steps. If requested compare roles, keep source, eligibility, evidence, weights and date per role.
