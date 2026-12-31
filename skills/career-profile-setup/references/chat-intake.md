# Conversation intake and DIY settings

## Quick start
Ask only: (1) target industry/role (custom values allowed), (2) location or work arrangement, (3) approximate career stage and relevant experience if they wish, (4) must-have and excluded job conditions. Salary and other details optional. Offer "skip", "change", "show my settings" and "export" at any time. Detailed mode uses all sections in profile-form.json. Never ask for protected personal data or unnecessary identifiers.

## Interactive UX contract
If the host provides supported inputs/actions, display labelled native inputs for text, multi-select, numbers, choice, repeatable records and weight sliders. Use an "Other / custom" free-entry option wherever categories are open. Provide a clear user-controlled confirm/edit action and keep changes pending until confirmed. Where the platform does not support dynamic form rendering, show the same questions in small conversational groups and accept free-text answers, partial answers, skips and revisions. This spec does not create a universal hosted form.

## Salary and work conditions
Allow any industry, location and valid currency code; hourly/monthly/annual and gross/net. Ask for minimum/maximum only if desired. Zero is literal; unknown is null. A salary range is a preference unless the user makes the minimum an explicit condition. If comparability is unknown (currency, period, gross/net, base vs variable), do not infer a hard-gate failure. Work arrangements, employment type, travel, commuting, scheduling, company type and any custom requirement may be configured; defaults are preferences, not hard requirements. Explicit exclusion rules need confirmed job evidence before applying.

## Skills and evidence
L0 not acquired; L1 awareness; L2 guided tasks; L3 independent routine work; L4 complex independent work; L5 designs methods. Null = unassessed. Assign unique evidence IDs (e.g. E1/P1) and skill IDs for references. Do not identify real employers unless necessary and user willingly provides them. Avoid confidential specifics, third-party data and sensitive attributes. Self-assessment is not employer certification.

## Weight customization
Ability fit and work preference are separate: fit measures requirements vs evidence; preference measures job characteristics vs goals. Allow 0 to disable a scoring factor, non-negative values up to 100, normalize within each axis independently. Default weights are neutral illustrative starting values. User can add a custom preferred factor as a custom preference with an ID beginning custom_ and a matching preference weight. Hard constraints are gates, not weighted preferences. Do not treat a high preference score as evidence of ability.

## Profile lifecycle
Review summary → confirmation → optional export. On "show settings", summarize only known preferences and mark unknown. On change, show old/new values without touching unrelated fields. On conversation reset, stop using prior profile and explain actual data deletion depends on host. Public repo never stores actual profiles. Use only blank or explicitly fictional examples in repository tests. Preserve current-chat continuity if available, but do not promise persistent storage across sessions.
