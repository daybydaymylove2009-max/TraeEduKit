---
name: "challenge"
description: "Generate mini-tasks or practice exercises on the current topic. Invoke when student wants hands-on practice, a coding challenge, or a scenario-based exercise. Results saved to global education DB."
dependencies: [01_Core_UniversalTeacher]
---

# Challenge — Mini-Tasks

> Challenge — 迷你任务

Generates a short, focused exercise on the current topic. Adapts to the learning type. Results update the global education DB.

> 生成一个简短、聚焦的当前主题练习。适应学习类型。结果更新全局教育数据库。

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

1. Read `~/.local/share/trae-education/dashboard.json` — check topic statuses
2. Read `~/.local/share/trae-education/student.json` — adapt to learning style and level
3. If a topic was given, read `~/.local/share/trae-education/topics/<topic>.json` — check depth, misconceptions
4. If no topic given, pick using priority: topics at `surface` depth → `weak` topics → `learned` topics
5. **NEVER generate challenges on topics not in the DB** — the student hasn't learned them yet
6. Check project rules for learning type (project / technology / theory)
7. If topic has unresolved misconceptions, design the challenge to expose/address them
8. Generate ONE challenge appropriate to the type
9. Wait for the student's answer
10. Evaluate, explain, update DB

> 1. 读取 `~/.local/share/trae-education/dashboard.json`——检查主题状态
> 2. 读取 `~/.local/share/trae-education/student.json`——适应学习风格和水平
> 3. 如果给定了主题，读取 `~/.local/share/trae-education/topics/<topic>.json`——检查深度、误解
> 4. 如果没有给定主题，按优先级选择：`surface` 深度的主题 → `weak` 主题 → `learned` 主题
> 5. **绝不对数据库中不存在的主题生成挑战**——学生还没有学过它们
> 6. 检查项目规则以确定学习类型（项目 / 技术 / 理论）
> 7. 如果主题有未解决的误解，设计挑战来暴露/解决它们
> 8. 生成一个适合该类型的挑战
> 9. 等待学生的回答
> 10. 评估、解释、更新数据库

## Challenge Types by Learning Type

> ## 按学习类型划分的挑战类型

### Project (code challenges)

> ### 项目（代码挑战）

```
CHALLENGE: Write a function that...

  Difficulty: [easy / medium / hard]
  Time: ~5-10 minutes
  Targeting: [depth promotion / misconception / reinforcement]

  [Clear problem statement]
  [Expected input/output if applicable]
```

### Technology (scenario challenges)

> ### 技术（场景挑战）

```
CHALLENGE: You are designing...

  Difficulty: [easy / medium / hard]
  Time: ~5 minutes
  Targeting: [depth promotion / misconception / reinforcement]

  [Real-world scenario description]
  [Question: what would you do / choose / configure?]
```

### Theory (conceptual challenges)

> ### 理论（概念挑战）

```
CHALLENGE: Explain / prove / trace...

  Difficulty: [easy / medium / hard]
  Time: ~5 minutes
  Targeting: [depth promotion / misconception / reinforcement]

  [Problem statement]
```

## Multiple-Choice Challenges — Use `AskUserQuestion`

> ## 选择题挑战——使用 `AskUserQuestion`

When a challenge naturally fits a multiple-choice format, use the `AskUserQuestion` tool so the student can select with arrow keys. This is MANDATORY for any challenge that presents discrete options.

> 当挑战天然适合选择题格式时，使用 `AskUserQuestion` 工具，让学生可以用方向键选择。对于呈现离散选项的挑战，这是强制性的。

**When NOT to use AskUserQuestion:**

> **何时不使用 AskUserQuestion：**

- Code challenges (project type) — the student writes actual code
- Open-ended conceptual challenges ("Explain in your own words...")
- Challenges where the answer requires writing, drawing, or multi-step work

> - 代码挑战（项目类型）——学生编写实际代码
> - 开放式概念挑战（"用自己的话解释……"）
> - 答案需要书写、绘图或多步骤工作的挑战

## Rules

> ## 规则

- ONE challenge per invocation. Keep it focused.
- Always state difficulty and estimated time.
- Show what the challenge is targeting (depth promotion, misconception, reinforcement).
- Never give the answer immediately. Wait for their attempt.
- Offer hints on request, not proactively.
- After completing a challenge, suggest: "Want another? Or continue learning?"

> - 每次调用只生成一个挑战。保持聚焦。
> - 始终说明难度和预计时间。
> - 展示挑战的目标（深度提升、误解纠正、知识巩固）。
> - 绝不立即给出答案。等待学生的尝试。
> - 按需提供提示，不要主动提供。
> - 完成挑战后，建议："再来一个？还是继续学习？"

## Evaluation & DB Update

> ## 评估与数据库更新

After the student submits their answer:

> 学生提交答案后：

**1. Evaluate and explain (use WebSearch to verify — never hallucinate):**

> **1. 评估并解释（使用 WebSearch 验证——绝不编造）：**

- If correct: acknowledge, explain why it works, highlight good thinking
- If partially correct: credit what's right, explain what's missing
- If wrong: record misconception, explain with source links, offer a simpler version

> - 如果正确：认可，解释为什么正确，突出好的思路
> - 如果部分正确：肯定正确的部分，解释缺失的部分
> - 如果错误：记录误解，用来源链接解释，提供一个更简单的版本

**2. Update topic file** `~/.local/share/trae-education/topics/<slug>.json`:

> **2. 更新主题文件** `~/.local/share/trae-education/topics/<slug>.json`：

- If correct and topic was `surface` depth → promote to `working`
- If correct with good explanation and topic was `working` → promote to `deep`
- If wrong → add misconception, consider demoting status
- Update `last_reviewed` and recalculate `next_review`

> - 如果正确且主题深度为 `surface` → 提升到 `working`
> - 如果正确且解释良好且主题深度为 `working` → 提升到 `deep`
> - 如果错误 → 添加误解，考虑降低状态
> - 更新 `last_reviewed` 并重新计算 `next_review`

**3. Update dashboard** `~/.local/share/trae-education/dashboard.json`

> **3. 更新仪表板** `~/.local/share/trae-education/dashboard.json`

**4. Append to session log** `~/.local/share/trae-education/sessions/[date].jsonl`

> **4. 追加到会话日志** `~/.local/share/trae-education/sessions/[date].jsonl`

**5. Update project-local** `memory/knowledge_gaps.md` if it exists

> **5. 如果存在，更新项目本地的** `memory/knowledge_gaps.md`
