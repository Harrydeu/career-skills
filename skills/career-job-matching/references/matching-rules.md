# Two-axis scoring

Ability: domain_experience (industry or transferable domain context), role_responsibilities (actual tasks and project evidence), technical_skills (role-specific tools/practices), education_credentials (relevant qualification evidence), transferable_skills (communication, analysis, leadership only when relevant and evidenced). Never count protected characteristics. Where criterion is irrelevant or unknown, rate null or use an explicitly confirmed zero weight; do not silently reweight.

Preference: compensation, career_growth, role_interest, work_life, employer, location, and user-defined preferred custom IDs. Treat work conditions as preferences unless explicitly designated hard requirements. No salary assumption.

Category rating: 1 strong evidence, 0.5 partial, 0 documented mismatch, null missing or uncertain. Every rating needs an evidence/unknown explanation. Weights are configurable nonnegative finite numbers, normalized within each axis. Each axis must have positive total weight.

For each axis, lower = 100 × sum(known_weight × rating)/sum(all_weight); upper = lower + 100 × sum(unknown_weight)/sum(all_weight). Known coverage = 100 × known_weight/sum(all_weight). Do not show a precise score if unknowns remain. An ability band (85+ high, 70+ promising, 55+ opportunistic, otherwise lower) is advisory only if at least 80% coverage and both bounds fall in same band. The preference axis has no default priority band; show tradeoffs.

Gate rules: unmet explicit mandatory requirement or explicit personal hard condition => blocked/clarify scope; ambiguous/unknown gate or incomplete JD => clarify first; fully known and no unmet gate => assessment only. Do not treat a desired experience number as mandatory unless JD says so. Trainable gaps do not erase genuine hard gates. Salary overlap or unknown comparison basis is uncertain rather than automatic failure. Do not rank by a combined single metric by default.
