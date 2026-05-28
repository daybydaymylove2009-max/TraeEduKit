---
name: "flashcards"
description: "Generate Anki-style flashcards from studied topics. Invoke when student wants flashcards for review, self-study, or export to Anki. Creates question/answer cards in Markdown and Anki-compatible CSV, prioritized by weak areas and misconceptions."
dependencies: [01_Core_UniversalTeacher]
---

# Flashcards — Anki-Style Card Generation

> # 抽认卡 — Anki 风格的卡片生成

Generates study flashcards from topics the student has already learned. Cards are prioritized by weakness, misconceptions, and spaced repetition schedule. Exports in Markdown and Anki-compatible CSV.

> 从学生已学习的主题中生成学习抽认卡。卡片按薄弱点、误解和间隔重复计划进行优先排序。以 Markdown 和 Anki 兼容的 CSV 格式导出。

## Pre-flight Check

> ## 预检查

Before executing this skill, perform these checks:

> 在执行此技能之前，执行以下检查：

1. **Check education DB exists.** Try to read `~/.local/share/trae-education/student.json`. If it doesn't exist:
   - Create directory structure: `~/.local/share/trae-education/{docs,topics,quizzes,sessions}`
   - Create a default `student.json` with `{"name": "Learner", "age": "adult", "level": "beginner", "known_subjects": [], "learning_style": ["examples_first", "analogies"], "frustrations": [], "goals": [{"goal": "Learn", "deadline": null}], "interests": [], "teacher_persona": "friendly older friend"}`
   - Create a default `dashboard.json` with `{"last_session": "[today]", "current_topic": "", "total_quizzes": 0, "average_score": 0, "stats": {"weak": 0, "learned": 0, "solid": 0}, "topics": {}}`
   - Do NOT block — execute the skill first, then save files in the background

> 1. **检查教育数据库是否存在。** 尝试读取 `~/.local/share/trae-education/student.json`。如果不存在：
>    - 创建目录结构和默认文件
>    - 不要阻塞——先执行技能，然后在后台保存文件

2. **Persist data after execution.** After completing the skill's main task, you MUST save/update the relevant DB files (topic files, dashboard, session log, docs). This is MANDATORY.

> 2. **执行后持久化数据。** 完成技能的主要任务后，你必须保存/更新相关的数据库文件（主题文件、仪表板、会话日志、文档）。这是强制性的。

## Process

> ## 流程

### 1. Load Context

> ### 1. 加载上下文

1. Read `~/.local/share/trae-education/dashboard.json` — get all topic statuses

> 1. 读取 `~/.local/share/trae-education/dashboard.json` — 获取所有主题状态

2. Read `~/.local/share/trae-education/student.json` — adapt card style to learning preferences

> 2. 读取 `~/.local/share/trae-education/student.json` — 根据学习偏好调整卡片风格

3. If a topic was given, read `~/.local/share/trae-education/topics/<topic>.json`

> 3. 如果指定了主题，读取 `~/.local/share/trae-education/topics/<topic>.json`

4. If no topic given, collect all topics from dashboard and read each topic file

> 4. 如果未指定主题，从仪表盘收集所有主题并读取每个主题文件

5. **NEVER generate flashcards for topics not in the DB**

> 5. **永远不要为数据库中不存在的主题生成抽认卡**

### 2. Prioritize Topics for Card Generation

> ### 2. 优先排列卡片生成的主题

1. **Weak topics** — most reinforcement needed

> 1. **薄弱主题** — 最需要强化

2. **Topics with unresolved misconceptions** — targeted cards to correct misunderstandings

> 2. **有未解决误解的主题** — 针对性卡片以纠正错误理解

3. **Topics with `next_review <= today`** — due for spaced repetition

> 3. **`next_review <= today` 的主题** — 到期需要间隔重复

4. **Topics at `surface` depth** — need more exposure

> 4. **深度为 `surface` 的主题** — 需要更多接触

5. **Learned topics** — general reinforcement

> 5. **已学习主题** — 一般性强化

6. **Solid topics** — fewer cards, focused on edge cases

> 6. **扎实主题** — 较少卡片，聚焦于边缘情况

### 3. Generate Cards

> ### 3. 生成卡片

For each topic, generate 5-10 flashcards using a mix of card types. **Use WebSearch to verify every fact.**

> 对每个主题，使用混合卡片类型生成 5-10 张抽认卡。**使用 WebSearch 验证每个事实。**

#### Card Types

> #### 卡片类型

**Definition** — core concept recall

> **定义型** — 核心概念回忆

```
Front: What is [concept]?
Back: [Concise definition]. [Why it matters in one sentence].
```

**Concept Application** — apply knowledge to a scenario

> **概念应用型** — 将知识应用到场景中

```
Front: You need to [scenario]. Which [concept/tool/approach] would you use and why?
Back: [Answer with reasoning]. [Key tradeoff or consideration].
```

**"What happens if..."** — trace behavior and consequences

> **"如果……会怎样"型** — 追踪行为和后果

```
Front: What happens if [specific situation]?
Back: [Step-by-step what occurs]. [Common mistake: ...].
```

**Compare/Contrast** — distinguish related concepts

> **比较/对比型** — 区分相关概念

```
Front: What is the difference between [concept A] and [concept B]?
Back: [A]: [key trait]. [B]: [key trait]. Key distinction: [one sentence].
```

**Fill-in-the-Blank** — active recall of specifics

> **填空型** — 主动回忆具体细节

```
Front: In [context], the ___ is responsible for [function].
Back: [answer]. [Brief explanation of why].
```

### 4. Export in Both Formats

> ### 4. 以两种格式导出

#### Markdown Format

> #### Markdown 格式

Save as `docs/flashcards-<topic-slug>.md` and `~/.local/share/trae-education/docs/flashcards-<topic-slug>.md`

> 保存为 `docs/flashcards-<topic-slug>.md` 和 `~/.local/share/trae-education/docs/flashcards-<topic-slug>.md`

#### Anki-Compatible CSV

> #### Anki 兼容 CSV

Save as `docs/flashcards-<topic-slug>.csv` and `~/.local/share/trae-education/docs/flashcards-<topic-slug>.csv`

> 保存为 `docs/flashcards-<topic-slug>.csv` 和 `~/.local/share/trae-education/docs/flashcards-<topic-slug>.csv`

- Semicolon-separated (Anki default)
- All fields double-quoted
- First row is header: `"Front";"Back";"Tags"`
- Tags: topic slug, card type, difficulty

> - 以分号分隔（Anki 默认）
> - 所有字段用双引号括起
> - 第一行为表头：`"Front";"Back";"Tags"`
> - 标签：主题 slug、卡片类型、难度

### 5. Show Summary

> ### 5. 显示摘要

```
── Flashcards Generated ──────────────────
  Topic: [topic name]
  Cards: [count] ([easy]/[medium]/[hard])
  Misconception cards: [count]
  Saved to: docs/ and global docs
  Import CSV into Anki: File > Import > select the .csv file
──────────────────────────────────────────
```

### 6. Update DB

> ### 6. 更新数据库

Append to session log and update dashboard.

> 追加到会话日志并更新仪表盘。

## Rules

> ## 规则

- **Only generate cards for studied topics.**

> - **仅为已学习的主题生成卡片。**

- **Verify facts with WebSearch.**

> - **使用 WebSearch 验证事实。**

- **Prioritize weak areas.**

> - **优先处理薄弱领域。**

- **Keep cards atomic.** One concept per card. If a card needs more than 3 sentences on the back, split it.

> - **保持卡片原子性。** 每张卡片一个概念。如果卡片背面需要超过 3 句话，请拆分它。

- **Respect student preferences.**

> - **尊重学生偏好。**

- **Regeneration is safe.** Running again overwrites previous files for that topic.

> - **重新生成是安全的。** 再次运行会覆盖该主题之前的文件。
