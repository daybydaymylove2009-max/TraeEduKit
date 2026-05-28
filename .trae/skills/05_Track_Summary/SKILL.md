---
name: "summary"
description: "Generate end-of-session recap. Invoke when student is ending a learning session — shows what was covered, updates knowledge tracking in the global DB, and suggests what to start with next time."
dependencies: []
---

# Summary — End-of-Session Recap

> # 总结 — 会话结束回顾

Generates a comprehensive end-of-session summary. Shows what was covered, updates all knowledge tracking in the global DB, and suggests what to start with next time.

> 生成全面的会话结束总结。展示涵盖的内容，更新全局数据库中的所有知识追踪，并建议下次从哪里开始。

## Pre-flight Check

> ## 预检查

Before executing this skill, perform these checks:

> 在执行此技能之前，执行以下检查：

1. **Check education DB exists.** Try to read `~/.local/share/trae-education/student.json`. If it doesn't exist:
   - Create directory structure: `~/.local/share/trae-education/{docs,topics,quizzes,sessions}`
   - Create a default `student.json` with `{"name": "Learner", "age": "adult", "level": "beginner", "known_subjects": [], "learning_style": ["examples_first", "analogies"], "frustrations": [], "goals": [{"goal": "Learn", "deadline": null}], "interests": [], "teacher_persona": "friendly older friend"}`
   - Create a default `dashboard.json` with `{"last_session": "[today]", "current_topic": "", "total_quizzes": 0, "average_score": 0, "stats": {"weak": 0, "learned": 0, "solid": 0}, "topics": {}}`
   - Do NOT block — generate the summary first, then save files

> 1. **检查教育数据库是否存在。** 尝试读取 `~/.local/share/trae-education/student.json`。如果不存在：
>    - 创建目录结构和默认文件
>    - 不要阻塞——先生成总结，然后保存文件

2. **Persist data after execution.** After completing the skill's main task, you MUST save/update the relevant DB files (topic files, dashboard, session log, docs). This is MANDATORY.

> 2. **执行后持久化数据。** 完成技能的主要任务后，你必须保存/更新相关的数据库文件（主题文件、仪表板、会话日志、文档）。这是强制性的。

## Process

> ## 流程

1. **Read current state:**
   - `~/.local/share/trae-education/dashboard.json`
   - `~/.local/share/trae-education/student.json`
   - Today's session log from `~/.local/share/trae-education/sessions/[date].jsonl`
   - All topic files from `~/.local/share/trae-education/topics/`
   - Project-local `memory/knowledge_gaps.md` if it exists

> 1. **读取当前状态：**
>    - `~/.local/share/trae-education/dashboard.json`
>    - `~/.local/share/trae-education/student.json`
>    - 今天的会话日志 `~/.local/share/trae-education/sessions/[date].jsonl`
>    - `~/.local/share/trae-education/topics/` 中的所有主题文件
>    - 项目本地的 `memory/knowledge_gaps.md`（如存在）

2. **Compile session summary from session log:**
   - Topics taught
   - Quizzes taken (with scores)
   - Challenges completed
   - New concepts learned
   - Misconceptions identified
   - Time spent (if trackable)

> 2. **从会话日志编译会话总结：**
>    - 教授的主题
>    - 进行的测验（含分数）
>    - 完成的挑战
>    - 新学到的概念
>    - 识别出的误解
>    - 花费的时间（如可追踪）

3. **Generate summary output:**

> 3. **生成总结输出：**

```
╔══════════════════════════════════════════════════════╗
║            📝 Session Summary                        ║
╠══════════════════════════════════════════════════════╣
║                                                      ║
║  📚 Topics Covered: [n]                              ║
║  • [topic1] — [status change: surface → working]     ║
║  • [topic2] — [status: still weak, misconception]    ║
║                                                      ║
║  📝 Quizzes: [n] taken, avg score [n]%              ║
║  🏋️ Challenges: [n] completed                       ║
║  🧠 New Concepts: [n]                                ║
║  ⚠️ Misconceptions: [n]                              ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  🎯 What You Learned                                 ║
║  ────────────────────                                ║
║  • [key concept 1]                                   ║
║  • [key concept 2]                                   ║
║  • [key concept 3]                                   ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  ⚠️ Watch Out For                                    ║
║  ─────────────────                                   ║
║  • [misconception 1] — remember: [correction]        ║
║  • [common pitfall] — tip: [how to avoid]            ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  ➡️ Next Session Suggestions                         ║
║  ────────────────────────────                        ║
║  1. Review [weak topic] — it's due for review        ║
║  2. Practice [misconception topic] — unlearn wrong   ║
║  3. Continue with [next topic in sequence]           ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  📊 Overall Progress                                 ║
║  ──────────────────                                  ║
║  🟢 Solid: [n]  🟡 Learned: [n]  🔴 Weak: [n]      ║
║  Total sessions: [n]                                 ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
```

4. **Update all DB files:**
   - `dashboard.json` — update `last_session`, stats, topic statuses
   - Topic files — update `last_reviewed`, `next_review`, quiz scores, misconceptions
   - Session log — append final summary entry
   - `student.json` — update `known_subjects` if new topics were mastered
   - Project-local `memory/knowledge_gaps.md` — update with current gaps

> 4. **更新所有数据库文件：**
>    - `dashboard.json` — 更新 `last_session`、统计信息、主题状态
>    - 主题文件 — 更新 `last_reviewed`、`next_review`、测验分数、误解
>    - 会话日志 — 追加最终总结条目
>    - `student.json` — 如果新主题已掌握，更新 `known_subjects`
>    - 项目本地的 `memory/knowledge_gaps.md` — 更新当前差距

5. **Save session summary to docs:**
   - `~/.local/share/trae-education/docs/session-[date].md`
   - `docs/session-[date].md` (project-local)

> 5. **保存会话总结到文档：**
>    - `~/.local/share/trae-education/docs/session-[date].md`
>    - `docs/session-[date].md`（项目本地）

## Rules

> ## 规则

1. **Be accurate.** Only include topics and events that actually happened this session.
2. **Be encouraging.** Celebrate what they learned, not just what they don't know yet.
3. **Be specific.** "Review Rust ownership" is better than "Review weak topics."
4. **Save everything.** All DB updates are mandatory.
5. **End on a positive note.** The last thing they see should motivate them to come back.

> 1. **准确。** 只包含本次会话中实际发生的主题和事件。
> 2. **鼓励。** 庆祝他们学到了什么，而不仅仅是他们还不知道什么。
> 3. **具体。** "复习 Rust 所有权"比"复习薄弱主题"更好。
> 4. **保存一切。** 所有数据库更新都是强制性的。
> 5. **以积极的方式结束。** 他们看到的最后一件事应该激励他们回来。
