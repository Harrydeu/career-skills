---
name: career-profile-setup
description: Create, update, display or export a customizable private career profile by guiding users through chat forms or conversational questions. Use for first-time setup, DIY industry and role settings, salary, work preferences, skill evidence, scoring weights, module toggles, or profile changes.
---

# Career Profile Setup

Read [chat-intake.md](references/chat-intake.md), [profile-form.json](references/profile-form.json), [profile-schema.json](references/profile-schema.json) and [profile-empty.json](references/profile-empty.json). These files are bundled so the setup skill is usable independently.

## Flow

1. Explain data privacy up front: this repository is public; do not request full name, personal contacts, government ID, medical data, access credentials, or confidential current employer/client information. Only request career-relevant optional information. Use current confirmed profile if the user already has one; do not overwrite it or duplicate questions.
2. Ask whether the user wants quick mode (target industry/role/location and key constraints only) or detailed mode. Allow any field to remain unknown, custom values, skip, back and edit, or cancel. Use a native interactive chat form when the host explicitly supports it; otherwise ask concise numbered questions one section at a time and accept natural-language responses. Use the form spec as field guidance, not executable UI. Do not claim the host can render controls if unavailable.
3. Gather background, target roles/industries, location, work conditions/pay, learning preferences, feature selection and weights as required. Let users customize industry and job names freely. Ask clarifying questions for meaningful salary ambiguities (currency, period, gross/net), not for unrelated details. Salary hard minimum is opt-in and comparability matters. Custom preferences can be required/preferred/exclude; label subjective preferences separately from job eligibility.
4. Map supplied information to the schema, with null/empty for skipped values. Use evidence records with stable IDs when provided; distinguish self-assessment, inferred/estimated and user-confirmed. Do not invent experience, language ability or outcome metrics. Use default weights only with disclosure; allow zero-weight categories and custom preference IDs in preference scoring; normalize nonnegative weights independently and require a positive sum.
5. Show a concise confirmation summary including scope, target roles, key constraints, salary basis (or unknown), weight settings, selected modules and missing fields. Ask for confirmation before treating the profile as a durable baseline. User can change any field.
6. Only store or export information at user's explicit direction. Default is current-chat use; do not silently save, commit or transmit it. If asked to export, return private JSON or a user-authorized local file under ignored `private/`. Explain users must bring a copy to a new session if it is not otherwise available. Never write personal data to this public repo. If requested to forget/reset within a conversation, stop using prior values; do not claim deletion by the platform.
7. Validate profile with `python scripts/validate_profile.py path/to/profile.json` (from this skill folder; requires jsonschema) or check against schema when execution unavailable. On correction request, patch only specified fields, revalidate and show changes. Profile setup always remains available regardless of enabled modules.

Return the confirmed configuration summary, user-controlled export option, and examples of natural-language tasks. Do not require a complete profile for useful one-off tasks; ask just the missing essential details.
