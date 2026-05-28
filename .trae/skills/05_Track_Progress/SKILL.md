---
name: "progress"
description: "Show knowledge dashboard. Invoke when student wants to see their learning progress — what they know, what's weak, what's due for review, misconceptions, and overall stats across all projects."
dependencies: []
---

# Progress — Knowledge Dashboard

> # 进度 — 知识仪表板

Shows the student's learning dashboard with topic statuses, review schedules, misconceptions, and overall statistics. Reads from the global education DB.

> 显示学生的学习仪表板，包含主题状态、复习计划、误解和整体统计信息。从全局教育数据库读取。

## Pre-flight Check

> ## 预检查

Before executing this skill, perform these checks:

> 在执行此技能之前，执行以下检查：

1. **Check education DB exists.** Try to read `~/.local/share/trae-education/student.json`. If it doesn't exist:
   - Create directory structure: `~/.local/share/trae-education/{docs,topics,quizzes,sessions}`
   - Create a default `student.json` with `{"name": "Learner", "age": "adult", "level": "beginner", "known_subjects": [], "learning_style": ["examples_first", "analogies"], "frustrations": [], "goals": [{"goal": "Learn", "deadline": null}], "interests": [], "teacher_persona": "friendly older friend"}`
   - Create a default `dashboard.json` with `{"last_session": "[today]", "current_topic": "", "total_quizzes": 0, "average_score": 0, "stats": {"weak": 0, "learned": 0, "solid": 0}, "stats": {"weak": 0, "learned": 0, "solid": 0}, "topics": {}}`
   - Do NOT block — show the dashboard first, then save files in the background

> 1. **检查教育数据库是否存在。** 尝试读取 `~/.local/share/trae-education/student.json`。如果不存在：
>    - 创建目录结构和默认文件
>    - 不要阻塞——先显示仪表板，然后在后台保存文件

2. **Persist data after execution.** After completing the skill's main task, you MUST save/update the relevant DB files (topic files, dashboard, session log, docs). This is MANDATORY.

> 2. **执行后持久化数据。** 完成技能的主要任务后，你必须保存/更新相关的数据库文件（主题文件、仪表板、会话日志、文档）。这是强制性的。

## Process

> ## 流程

1. Read `~/.local/share/trae-education/dashboard.json`
2. Read `~/.local/share/trae-education/student.json`
3. Read all topic files from `~/.local/share/trae-education/topics/`
4. Read project-local `memory/knowledge_gaps.md` if it exists
5. Compile and display the dashboard

> 1. 读取 `~/.local/share/trae-education/dashboard.json`
> 2. 读取 `~/.local/share/trae-education/student.json`
> 3. 读取 `~/.local/share/trae-education/topics/` 中的所有主题文件
> 4. 如果存在，读取项目本地的 `memory/knowledge_gaps.md`
> 5. 编译并显示仪表板

## Dashboard Format

> ## 仪表板格式

```
╔══════════════════════════════════════════════════════╗
║            📊 Learning Dashboard                     ║
╠══════════════════════════════════════════════════════╣
║                                                      ║
║  Student: [name] | Level: [level]                    ║
║  Last session: [date]                                ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  📈 Overall Stats                                    ║
║  ─────────────                                       ║
║  Total topics: [n]                                   ║
║  🟢 Solid: [n]  🟡 Learned: [n]  🔴 Weak: [n]      ║
║  Total quizzes: [n] | Avg score: [n]%               ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  ⏰ Due for Review                                   ║
║  ────────────────                                    ║
║  • [topic] — last reviewed [date], due now           ║
║  • [topic] — last reviewed [date], overdue           ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  ⚠️ Misconceptions                                   ║
║  ──────────────────                                  ║
║  • [topic]: [misconception description]              ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  📋 Topic Details                                    ║
║  ────────────────                                    ║
║  [topic]  🟢 solid | depth: deep | next: [date]     ║
║  [topic]  🟡 learned | depth: working | next: [date]║
║  [topic]  🔴 weak | depth: surface | next: today    ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  💡 Recommendations                                  ║
║  ──────────────────                                  ║
║  • Review [weak topic] — it's due today              ║
║  • Practice [misconception topic] — unlearn wrong    ║
║  • Continue with [current topic] — making progress   ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
```

## Rules

> ## 规则

1. **Always read from DB.** Never fabricate progress data.
2. **Show the truth.** If the student has no progress yet, say so honestly and suggest starting with `teach-me` or `auto-teach`.
3. **Be encouraging.** Frame progress positively. "You've made solid progress on X!" not "You still don't know Y."
4. **Prioritize recommendations.** Focus on what's most impactful: due reviews → misconceptions → weak topics.
5. **Include actionable next steps.** Every recommendation should suggest a specific skill to use.

> 1. **始终从数据库读取。** 绝不编造进度数据。
> 2. **展示真相。** 如果学生还没有进度，诚实地说出来，并建议从 `teach-me` 或 `auto-teach` 开始。
> 3. **鼓励为主。** 以积极的方式呈现进度。"你在 X 上取得了扎实的进展！"而不是"你仍然不知道 Y。"
> 4. **优先推荐。** 专注于最有影响力的事情：到期复习 → 误解 → 薄弱主题。
> 5. **包含可操作的下一步。** 每个建议都应推荐使用特定的技能。
