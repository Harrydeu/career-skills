---
name: career-job-search
description: Generate job search strategies, role synonyms, keywords, Boolean strings, filters and verified job leads for any user-selected industry. Use for finding jobs, search terms, job boards or employer-specific searches.
---

# Job Search

Read [search-playbook.md](references/search-playbook.md). Obtain current confirmed profile or immediate role/industry/location inputs. If unavailable, ask only essential context or give a generic clearly labelled plan; offer profile setup. Respect enabled modules and current overrides.

1. Resolve role family from user terms, duties and available synonyms. Use appropriate local and English vocabulary where relevant. Do not assume all sectors have equivalent titles.
2. Generate 3–6 concise queries (exact title, related titles, broad role+domain, employer-focused if applicable), plain-language alternatives, and location/date/seniority/work-type filters. Do not hardcode country, platform, salary or language.
3. Keep hard requirements separate from search filters. Do not reject unknown salary or location; verify actual JD and explicit constraints. Avoid broad NOT terms that accidentally exclude relevant mixed roles. Use user-provided exclusions; no sector exclusions by default.
4. For live jobs, use authorized search tools/current sources; retrieve actual role/employer/location, URL, posting date if available, checked date, job status and JD evidence. Prefer official careers and relevant reputable local sources. If no search access, return strategy and state no live verification. Never invent opens or imply a search ran.
5. Deduplicate confirmed IDs/URLs, label possible duplicates if uncertain. If results sparse, relax nonessential filters or suggest alternative boards; never expand hard gates without user approval.
6. Send actual JD to job matching when requested, not a title-based fit score.

Output: scope, selected queries with plain fallback, filters, reason, and optional verified lead table with source/status/date. Report unknowns and next step.
