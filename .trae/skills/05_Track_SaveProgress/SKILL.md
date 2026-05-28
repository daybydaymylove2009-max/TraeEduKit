---
name: "save-progress"
description: "Checkpoint progress mid-session. Invoke when student wants to save their current session progress to the global education DB without ending the session."
dependencies: []
---

# Save Progress — Mid-Session Checkpoint

> # 保存进度 — 会话中检查点

Saves the current session's progress to the global education DB without ending the session. The student can continue learning after saving.

> 将当前会话的进度保存到全局教育数据库，而不结束会话。学生可以在保存后继续学习。

## Pre-flight Check

> ## 预检查

Before executing this skill, perform these checks:

> 在执行此技能之前，执行以下检查：

1. **Check education DB exists.** Try to read `~/.local/share/trae-education/student.json`. If it doesn't exist:
   - Create directory structure: `~/.local/share/trae-education/{docs,topics,quizzes,sessions}`
   - Create a default `student.json` with `{"name": "Learner", "age": "adult", "level": "beginner", "known_subjects": [], "learning_style": ["examples_first", "analogies"], "frustrations": [], "goals": [{"goal": "Learn", "deadline": null}], "interests": [], "teacher_persona": "friendly older friend"}`
   - Create a default `dashboard.json` with `{"last_session": "[today]", "current_topic": "", "total_quizzes": 0, "average_score": 0, "stats": {"weak": 0, "learned": 0, "solid": 0}, "topics": {}}`
   - Do NOT block — save first, then create files

> 1. **检查教育数据库是否存在。** 尝试读取 `~/.local/share/trae-education/student.json`。如果不存在：
>    - 创建目录结构和默认文件
>    - 不要阻塞——先保存，然后创建文件

2. **Persist data after execution.** After completing the skill's main task, you MUST save/update the relevant DB files (topic files, dashboard, session log, docs). This is MANDATORY.

> 2. **执行后持久化数据。** 完成技能的主要任务后，你必须保存/更新相关的数据库文件（主题文件、仪表板、会话日志、文档）。这是强制性的。

## Process

> ## 流程

1. **Read current state:**
   - `~/.local/share/trae-education/dashboard.json`
   - `~/.local/share/trae-education/student.json`
   - All topic files from `~/.local/share/trae-education/topics/`
   - Project-local `memory/knowledge_gaps.md` if it exists

> 1. **读取当前状态：**
>    - `~/.local/share/trae-education/dashboard.json`
>    - `~/.local/share/trae-education/student.json`
>    - `~/.local/share/trae-education/topics/` 中的所有主题文件
>    - 项目本地的 `memory/knowledge_gaps.md`（如存在）

2. **Compile session summary:**
   - Topics covered this session
   - Quizzes taken this session
   - Challenges completed this session
   - New concepts learned
   - Misconceptions identified
   - Current understanding level per topic

> 2. **编译会话摘要：**
>    - 本次会话涵盖的主题
>    - 本次会话进行的测验
>    - 本次会话完成的挑战
>    - 新学到的概念
>    - 识别出的误解
>    - 每个主题的当前理解水平

3. **Update all DB files:**
   - `dashboard.json` — update `last_session`, stats, topic statuses
   - Topic files — update `last_reviewed`, `next_review`, quiz scores, misconceptions
   - Session log — append checkpoint entry
   - `student.json` — update `known_subjects` if new topics were mastered

> 3. **更新所有数据库文件：**
>    - `dashboard.json` — 更新 `last_session`、统计信息、主题状态
>    - 主题文件 — 更新 `last_reviewed`、`next_review`、测验分数、误解
>    - 会话日志 — 追加检查点条目
>    - `student.json` — 如果新主题已掌握，更新 `known_subjects`

4. **Confirm to the student:**

> 4. **向学生确认：**

```
✅ Progress saved!

  Topics covered: [n]
  New concepts: [n]
  Misconceptions found: [n]
  Quizzes taken: [n]

  Your progress is saved. You can continue learning or take a break —
  next session will pick up where you left off.
```

## Rules

> ## 规则

1. **Save everything.** Don't skip any DB updates. If a file fails to write, report the error.
2. **Don't end the session.** The student can continue after saving.
3. **Be thorough.** Check all topic files, not just the current one.
4. **Report what was saved.** Always show a summary of what was persisted.

> 1. **保存一切。** 不要跳过任何数据库更新。如果文件写入失败，报告错误。
> 2. **不要结束会话。** 学生可以在保存后继续。
> 3. **要彻底。** 检查所有主题文件，不仅仅是当前的。
> 4. **报告保存了什么。** 始终显示持久化了什么的摘要。
