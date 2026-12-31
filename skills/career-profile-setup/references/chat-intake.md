# Conversation intake and DIY settings

## Quick start
Ask only: (1) target industry/role (custom values allowed), (2) location or work arrangement, (3) approximate career stage and relevant experience if they wish, (4) must-have and excluded job conditions. Salary and other details optional. Offer "skip", "change", "show my settings" and "export" at any time. Detailed mode uses all sections in profile-form.json. Never ask for protected personal data or unnecessary identifiers.

## Interactive UX contract
First check the host's actual capabilities. Prefer a real native chat form with labelled inputs, multi-select, numbers, repeatable records and sliders if possible. If a full form is not possible but structured user-question controls exist, invoke them rather than printing options as prose. Present the available choice controls for finite choices and include skip/custom through host's supported mechanisms. Do not use markdown tables, bullets, or fake buttons as a substitute for available native selection controls. Keep each step small and advance only after submitted user input. If the host can only display text, explicitly say interactive controls are unavailable and ask one short question with numbered options (accept one/multiple option numbers or short free text). Use text input for open-ended experience, company/role names and custom constraints; offer suggested common role names/locations only when grounded and useful. Provide user-controlled confirm/edit; keep changes pending until confirmed. This specification cannot create host capabilities or force every AI to render widgets.

### Example of a text-only fallback (only when no interactive input is available)

“当前界面不支持可点击选项。你的职业阶段是？1 学生/应届；2 职场早期；3 职场中期；4 资深；5 转行；6 跳过。回复数字即可。”

Then ask the next necessary question instead of showing the entire intake at once.

## Salary and work conditions
Allow any industry, location and valid currency code; hourly/monthly/annual and gross/net. Ask for minimum/maximum only if desired. Zero is literal; unknown is null. A salary range is a preference unless the user makes the minimum an explicit condition. If comparability is unknown (currency, period, gross/net, base vs variable), do not infer a hard-gate failure. Work arrangements, employment type, travel, commuting, scheduling, company type and any custom requirement may be configured; defaults are preferences, not hard requirements. Explicit exclusion rules need confirmed job evidence before applying.

## Skills and evidence
L0 not acquired; L1 awareness; L2 guided tasks; L3 independent routine work; L4 complex independent work; L5 designs methods. Null = unassessed. Assign unique evidence IDs (e.g. E1/P1) and skill IDs for references. Do not identify real employers unless necessary and user willingly provides them. Avoid confidential specifics, third-party data and sensitive attributes. Self-assessment is not employer certification.

## Weight customization
Ability fit and work preference are separate: fit measures requirements vs evidence; preference measures job characteristics vs goals. Allow 0 to disable a scoring factor, non-negative values up to 100, normalize within each axis independently. Default weights are neutral illustrative starting values. User can add a custom preferred factor as a custom preference with an ID beginning custom_ and a matching preference weight. Hard constraints are gates, not weighted preferences. Do not treat a high preference score as evidence of ability.

## Profile lifecycle
Review summary → confirmation → optional export. On "show settings", summarize only known preferences and mark unknown. On change, show old/new values without touching unrelated fields. On conversation reset, stop using prior profile and explain actual data deletion depends on host. Public repo never stores actual profiles. Use only blank or explicitly fictional examples in repository tests. Preserve current-chat continuity if available, but do not promise persistent storage across sessions.
