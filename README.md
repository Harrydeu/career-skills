# Career Skills · 职业发展 AI 技能库

A customizable, industry-neutral AI Skill Library for job search, career development and personal growth across industries.

**Version: v0.2.0-static** · Public, chat-first, privacy-aware. Seven modular skills, portable profile configuration, and deterministic two-axis job scoring. Includes a stand-alone browser profile configurator (GitHub Pages deployment optional). No global Skill installation, live job feed or automation is included.

## Browser studio / 网页档案配置器

- [配置器源文件](docs/index.html) · [分享与部署指南](SHARE.md)
- 点击填写快速或详细档案、自由添加行业和岗位、设置薪资和硬性条件、调整评分权重。
- 一键复制包含私人档案的 AI 指令，或下载 JSON；之后可导入继续编辑。
- 无需账户、无 API、无第三方脚本、无浏览器持久存储。本页本身不上传填写内容，关闭页面前请主动导出。
- 若仓库已启用 GitHub Pages，打开 [配置器](https://harrydeu.github.io/career-skills/)；否则下载仓库解压后用浏览器打开 docs/index.html 即可。

## Quick start / 开始使用

1. In a repository-aware AI, open this repository; otherwise provide the relevant Skill folders and references via the AI's supported file/prompt mechanism.
2. Read [START_HERE.md](START_HERE.md) and paste its first-use prompt.
3. Tell the AI: "创建我的职业档案" / "Set up my career profile." Configure via a native chat form or interactive choice controls if the platform supports them; if neither is available, use short numbered questions.
4. Review and confirm. Keep your real data private; export only to a private destination if you choose.
5. Then talk naturally: "帮我找工作", "分析这个JD", "改一下我的期望薪资", "帮我准备面试", "安排这周学习".

No memorized command names required when the AI has read [AGENTS.md](AGENTS.md). Individual skills may also be read directly. The project ships a portable form specification and conversation protocol, **not** a universal chat-widget engine. Rendering depends on the host; numbered chat intake works without widgets.

## DIY configuration

Industry and role names are free-entry; users may skip any input. Options include education/experience and skills, target employers/industries/roles, locations, remote arrangement, employment type, exclusions, salary currency/hourly/monthly/annual/gross or net, commute, travel, schedule, company type, custom required/preferred/excluded conditions, learning time/budget/resource language and horizon.

Two independent weight maps can be adjusted: ability fit and work preferences. User-defined preferred factors can have their own weight; hard requirements remain separate gates. Modules can be enabled or disabled, and explicit current requests may override a toggle without changing saved preferences.

- [Profile onboarding Skill](skills/career-profile-setup/SKILL.md)
- [Portable form specification](skills/career-profile-setup/references/profile-form.json)
- [JSON profile schema](skills/career-profile-setup/references/profile-schema.json)
- [Blank profile template](skills/career-profile-setup/references/profile-empty.json)
- [Fictional cross-industry examples](examples/FICTIONAL_CASES.md)

## Seven skills

| Skill | Entry | Purpose |
| --- | --- | --- |
| Career Profile Setup | [career-profile-setup](skills/career-profile-setup/SKILL.md) | Chat onboarding, DIY settings, private export |
| Job Search | [career-job-search](skills/career-job-search/SKILL.md) | Search queries, filters, optional verified listings |
| Job Matching | [career-job-matching](skills/career-job-matching/SKILL.md) | JD requirements, gates, two independent score ranges |
| Company Intelligence | [career-company-research](skills/career-company-research/SKILL.md) | Employer claims, verification, private watchlist |
| Skill Gap | [career-skill-gap](skills/career-skill-gap/SKILL.md) | Role-relevant learning and evidence projects |
| CV & Interview | [career-cv-interview](skills/career-cv-interview/SKILL.md) | Truthful resume, cover letters and practice |
| Career Roadmap | [career-roadmap](skills/career-roadmap/SKILL.md) | Milestones, adaptable review and planning |

## Privacy / 隐私

This public repository contains only blank templates, generic rules and clearly fictional examples, not user records. Never commit a real profile, resume, salary, private employer information, actual application records, secrets or personal contact details here. Current-chat data is governed by your AI provider's policy. If you request persistent data, use a private export or the ignored local `private/` directory, and do not transmit it without review. The gitignore helps protect common filenames but is not a substitute for checking each commit. A new AI session may need the confirmed profile again; no cross-session memory is guaranteed.

This library supports the user's own career decisions, not automated selection of other job candidates. It does not guarantee jobs, salaries, credentials or offers. Live research requires access to current sources and explicit verification.

## Tests and utilities

With Python 3.10+:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -p "test_*.py"
python skills/career-profile-setup/scripts/validate_profile.py examples/fictional-software.json
python skills/career-job-matching/scripts/score.py examples/fictional-score-input.json
```

The scoring utility normalizes user-selected weights separately for each axis, handles unknowns as bounded uncertainty and keeps unmet/unknown gates independent of capability and preference. The profile validator checks schema and cross-field rules without echoing private values. Tests cover static structure, input validation, cross-industry examples and deterministic scores. Conversational quality and host-specific widgets still require real AI testing; use scenario specifications to guide it.

## Portability and status

These are conventional Skill folders with `SKILL.md` metadata plus references and optional scripts; reading repository instructions is not the same as installing a global Skill. A host may need import/package adaptation and may not render chat forms. For standalone setup, keep the bundled profile references with the skill. Other skills accept a confirmed profile supplied privately.

Public source can be browsed and shared as a URL. No open-source license has been selected yet; public visibility alone does not grant broad reuse or redistribution rights. See [CHANGELOG.md](CHANGELOG.md) for current scope.
