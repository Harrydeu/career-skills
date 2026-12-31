# Career Skills — repository instructions

This is a public, industry-neutral career-development library. Never write actual personal profiles, resumes, salaries, contact details, employers' nonpublic information, credentials or user-specific job history into this repository. All examples must be clearly fictional or blank. Private profile data stays in the chat, a user-authorized private location, or an ignored local `private/` directory only after explicit permission; never automatically commit it. A public GitHub repository is not private storage.

## Natural-language routing

Read the matching entry and necessary references before answering. No exact Skill name is required. The user can ask in any language.

| Intent | Entry |
| --- | --- |
| First use, create/modify profile, configure salary/industry, show settings | `skills/career-profile-setup/SKILL.md` |
| Find jobs, search keywords, job recommendations | `skills/career-job-search/SKILL.md` |
| Analyze JD, fit score, worth applying | `skills/career-job-matching/SKILL.md` |
| Research employers, offices, products, hiring | `skills/career-company-research/SKILL.md` |
| Skills gaps, learning, portfolio | `skills/career-skill-gap/SKILL.md` |
| CV, cover letter, interview | `skills/career-cv-interview/SKILL.md` |
| Roadmap, recurring review, milestones | `skills/career-roadmap/SKILL.md` |

If the user explicitly asks for a Skill menu, show all seven with natural-language examples. Combine relevant modules for compound requests. Respect module toggles unless user explicitly requests that module for the current turn; explain and offer enabling permanently without doing so silently. Profile setup is always available. If no profile is available, ask only context essential for the immediate task or offer first-time setup; never require all fields before providing useful help.

## Data and execution rules

- User's latest confirmed profile and explicit prompt override default assumptions. Ask only for consequential ambiguity; missing values are unknown, not zero or rejection.
- Use the profile schema and chat intake references; do not pretend all AI platforms support interactive forms. Fall back to numbered questions.
- Only evaluate a user's own career choices (not automated selection decisions over other candidates). Separate factual job eligibility, ability fit and personal preferences. Never use sensitive characteristics or infer protected traits for scoring.
- Only use verified evidence where factual claims are needed. Do not invent listings, job requirements, credentials, achievements, compensation or company presence.
- Read policy/official or current job sources when current information is requested. Do not automate scraping, applications, reminders, or external communications without separate authorization.
- Public content must remain free of personal data. Show any profile changes before saving. A local ignored file is not automatically backed up or secure; share only with permission.
- Keep skills self-contained, references concise, and scripts deterministic. Run tests before committing and state actual validation scope. Do not claim globally installed Skills, live results or automation when not performed.
