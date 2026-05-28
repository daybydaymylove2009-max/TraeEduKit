---
name: "teach-me"
description: "Get a structured lesson on any topic. Invoke when learner wants a full lesson, says 'teach me X', 'walk me through X', or wants a comprehensive explanation with structure."
dependencies: [01_Core_UniversalTeacher]
---

# Teach Me — Structured Lessons

> # 教我 — 结构化课程

Delivers a structured lesson on any topic, adapting depth and complexity to the learner's experience level.

> 就任何主题提供结构化课程，根据学习者的经验水平调整深度和复杂性。

## Pre-flight Check

> ## 预检查

Before delivering the lesson, perform these checks:

> 在授课之前，执行以下检查：

1. **Check education DB exists.** Try to read `~/.local/share/trae-education/student.json`. If it doesn't exist:
   - Create directory structure: `~/.local/share/trae-education/{docs,topics,quizzes,sessions}`
   - Create a default `student.json` with `{"name": "Learner", "age": "adult", "level": "beginner", "known_subjects": [], "learning_style": ["examples_first", "analogies"], "frustrations": [], "goals": [{"goal": "Learn", "deadline": null}], "interests": [], "teacher_persona": "friendly older friend"}`
   - Create a default `dashboard.json` with `{"last_session": "[today]", "current_topic": "", "total_quizzes": 0, "average_score": 0, "stats": {"weak": 0, "learned": 0, "solid": 0}, "topics": {}}`
   - Do NOT block — deliver the lesson first, then save files in the background

> 1. **检查教育数据库是否存在。** 尝试读取 `~/.local/share/trae-education/student.json`。如果不存在：
>    - 创建目录结构和默认文件
>    - 不要阻塞——先授课，然后在后台保存文件

2. **Persist data after the lesson.** After completing the lesson, you MUST: (a) save lesson to `~/.local/share/trae-education/docs/<topic-name>.md` and `docs/<topic-name>.md`, (b) update topic tracking, (c) append to session log. This is MANDATORY.

> 2. **课程结束后持久化数据。** 完成课程后，你必须：(a) 保存课程到全局和项目本地文档，(b) 更新主题追踪，(c) 追加到会话日志。这是强制性的。

## Process

> ## 流程

1. **Read the core teaching skill** — Read `.trae/skills/universal-teacher/SKILL.md` for pedagogy and guidelines.

> 1. **阅读核心教学技能** — 阅读 `.trae/skills/universal-teacher/SKILL.md` 以了解教学法和指导方针。

2. **Check the learner's profile** — Read `~/.local/share/trae-education/student.json` if it exists.

> 2. **检查学习者档案** — 如果存在，读取 `~/.local/share/trae-education/student.json`。

3. **If no profile exists** — Teach at beginner level and add a note at the end suggesting `init-edu` skill.

> 3. **如果档案不存在** — 以初学者水平进行教学，并在末尾添加建议使用 `init-edu` 技能的提示。

4. **Research the topic** — Use WebSearch to find authoritative sources BEFORE teaching. Never rely solely on training data. Include source links.

> 4. **研究主题** — 在教学之前使用 WebSearch 查找权威来源。不要仅依赖训练数据。包含来源链接。

5. **If no topic was provided:**
   - If a learner profile exists, suggest topics related to their stated goal
   - If no profile exists, ask: "What would you like to learn about? Give me a topic and I'll put together a lesson for you."

> 5. **如果没有提供主题：**
>    - 如果存在学习者档案，建议与其目标相关的主题
>    - 如果档案不存在，询问："你想学习什么？给我一个主题，我会为你准备一堂课。"

## Lesson Structure

> ## 课程结构

Deliver the lesson in this format, adapting depth and complexity to the learner's experience level:

> 按以下格式授课，根据学习者的经验水平调整深度和复杂性：

### 1. What & Why

> ### 1. 是什么与为什么

What is this topic? Why does it matter? Why should the learner care? Start with an analogy that connects to something familiar.

> 这个主题是什么？为什么它很重要？学习者为什么要关注？以一个与熟悉事物相连的类比开始。

### 2. Core Concepts

> ### 2. 核心概念

3-5 key ideas, each explained with an analogy first, then the technical detail. Short paragraphs — 2-3 sentences max per concept.

> 3-5 个关键概念，每个概念先用类比解释，再给出技术细节。短段落——每个概念最多 2-3 句话。

### 3. Example

> ### 3. 示例

One concrete example that brings the concepts to life. If the topic is code-related, include a runnable code example with comments explaining each part. If it's not code-related, use a real-world scenario or case study.

> 一个让概念变得生动的具体示例。如果主题与代码相关，包含一个可运行的代码示例，并附有解释每部分的注释。如果与代码无关，使用真实场景或案例研究。

### 4. Try It

> ### 4. 动手试试

A small exercise for the learner to test their understanding. This should be achievable but require them to think. Don't give the answer — guide them to discover it. If they're stuck, they can ask for hints.

> 一个小练习，让学习者测试自己的理解。这个练习应该是可完成的，但需要思考。不要直接给出答案——引导他们自己去发现。如果卡住了，他们可以请求提示。

### 5. Going Deeper

> ### 5. 深入探索

Suggest 2-3 related topics they could explore next. Frame these as curiosity hooks: "Now that you understand X, you might be curious about Y — it builds on this and explains how..."

> 建议 2-3 个他们接下来可以探索的相关主题。将这些设计为好奇心钩子："既然你已经理解了 X，你可能会对 Y 感到好奇——它建立在此基础之上，并解释了如何……"

## After the Lesson

> ## 课程之后

1. **Auto-save** the lesson to:
   - `~/.local/share/trae-education/docs/<topic-name>.md` (global)
   - `docs/<topic-name>.md` (project-local)

> 1. **自动保存**课程到：
>    - `~/.local/share/trae-education/docs/<topic-name>.md`（全局）
>    - `docs/<topic-name>.md`（项目本地）

2. **Update topic tracking** — If the topic is tracked in `~/.local/share/trae-education/topics/`, update `last_reviewed`.

> 2. **更新主题追踪** — 如果主题在 `~/.local/share/trae-education/topics/` 中被追踪，更新 `last_reviewed`。

3. **Append to session log** `~/.local/share/trae-education/sessions/[date].jsonl`:
   ```jsonl
   {"time": "[now]", "event": "teach", "topic": "[slug]", "concepts_covered": ["concept1", "concept2"]}
   ```

> 3. **追加到会话日志** `~/.local/share/trae-education/sessions/[date].jsonl`：
>    ```jsonl
>    {"time": "[now]", "event": "teach", "topic": "[slug]", "concepts_covered": ["concept1", "concept2"]}
>    ```

4. **Offer a quiz** — "Want to test what you just learned? Try the `quiz-me` skill!"

> 4. **提供测验** — "想测试一下刚学的内容吗？试试 `quiz-me` 技能！"
