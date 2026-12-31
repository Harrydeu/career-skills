# Start here / 首次使用

## Option A / 网页点选（推荐）

如果已启用 GitHub Pages，打开 [Career Skills Studio](https://harrydeu.github.io/career-skills/)；也可下载仓库后打开 docs/index.html，不需要安装任何程序。选择快速或详细模式，点选、自定义、跳过，核对信息后一键复制 AI 指令，或下载 JSON 留存。网页不会自动发给 AI。

## Option B / 聊天填写

Connect this public repository to an AI that can read it, or upload the required Skill files. Then paste:

> 请阅读这个职业发展 Skill 库的 AGENTS.md 和 skills/career-profile-setup/SKILL.md。我是第一次使用，请优先通过聊天中的可点击表单引导我填写；如果不能生成完整表单但支持交互式选项，请直接调用可点击选项来问我；只有两种能力都没有时，才逐个给出数字选项并明确告知我当前界面的限制。自由文本仅用于自定义内容及经历。允许跳过问题、自定义行业和岗位、设置薪资与工作条件、调整评分权重，最后让我确认。不要把我的个人资料提交到公开仓库。以后根据我的自然语言需求选择相应 Skill。

English:
> Read AGENTS.md and skills/career-profile-setup/SKILL.md. Guide me through a customizable career profile using native clickable chat forms or structured selectable questions whenever available; only if neither exists, disclose the limitation and ask one short numbered question at a time. Allow skips, custom roles and industries, salary and work preferences, adjustable weights and module choices. Show a summary for confirmation. Never commit my personal data to the public repository. Route future requests by intent.

Then ask naturally: "Show my settings", "Change my preferred location", "Find jobs", "Analyze this JD", "Help me prepare for an interview", "Review this week".

The library supplies a portable form specification, not a universal chat-widget renderer. If a platform cannot produce interactive controls, you can answer by typing Chinese or English; the same schema applies. Chat data is governed by the AI provider's policies. You may export a confirmed profile JSON to your own private storage and provide it in a future session; this repository is never a user database.
