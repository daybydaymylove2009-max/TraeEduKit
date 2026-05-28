---
name: "quiz-me"
description: "Test understanding with adaptive quizzes. Invoke when learner wants to be quizzed, tested, or asked questions on any topic — programming, protocols, algorithms, tools, or any subject they are studying."
dependencies: [01_Core_UniversalTeacher]
---

# Quiz Me

> 考考我

Interactive quiz that tests understanding through a mix of multiple-choice and open-ended questions. All results are saved to the global education DB.

> 通过混合选择题和开放式问题来测试理解能力的互动测验。所有结果保存到全局教育数据库。

## How to Use

> 如何使用

Invoke when the learner wants to be quizzed. Examples: "quiz me on TCP sockets", "test me on sorting algorithms", "quiz me on git"

> 当学习者想要接受测验时调用。示例："quiz me on TCP sockets"、"test me on sorting algorithms"、"quiz me on git"

## Pre-flight Check

> ## 预检查

Before starting the quiz, perform these checks:

> 在开始测验之前，执行以下检查：

1. **Check education DB exists.** Try to read `~/.local/share/trae-education/student.json`. If it doesn't exist:
   - Create directory structure: `~/.local/share/trae-education/{docs,topics,quizzes,sessions}`
   - Create a default `student.json` with `{"name": "Learner", "age": "adult", "level": "beginner", "known_subjects": [], "learning_style": ["examples_first", "analogies"], "frustrations": [], "goals": [{"goal": "Learn", "deadline": null}], "interests": [], "teacher_persona": "friendly older friend"}`
   - Create a default `dashboard.json` with `{"last_session": "[today]", "current_topic": "", "total_quizzes": 0, "average_score": 0, "stats": {"weak": 0, "learned": 0, "solid": 0}, "topics": {}}`
   - Do NOT block — start the quiz, then save files in the background

> 1. **检查教育数据库是否存在。** 尝试读取 `~/.local/share/trae-education/student.json`。如果不存在：
>    - 创建目录结构和默认文件
>    - 不要阻塞——先开始测验，然后在后台保存文件

2. **MANDATORY: Use AskUserQuestion for ALL multiple-choice questions.** This is not optional. Every multiple-choice question MUST use the `AskUserQuestion` tool with exactly 4 options. If the tool is unavailable, fall back to plain text but note this is a degraded experience.

> 2. **强制要求：所有选择题必须使用 AskUserQuestion。** 这不是可选的。每道选择题都必须使用 `AskUserQuestion` 工具并提供恰好4个选项。如果工具不可用，回退到纯文本但注明这是降级体验。

3. **MANDATORY: Save quiz results to DB after quiz ends.** Write quiz record, update topic file, update dashboard, append to session log. This is not optional.

> 3. **强制要求：测验结束后必须将结果保存到数据库。** 写入测验记录、更新主题文件、更新仪表板、追加到会话日志。这不是可选的。

## Quiz Flow

> 测验流程

### Setup

> 准备

1. Read `~/.local/share/trae-education/dashboard.json` — check topic statuses
2. Read `~/.local/share/trae-education/student.json` — adapt to learning style
3. If a topic was given, read `~/.local/share/trae-education/topics/<topic>.json` if it exists — check for unresolved misconceptions and previous scores
4. If no topic given, pick from: first any topics with `next_review <= today`, then `weak` topics, then `learned` topics
5. Also check project-local `memory/knowledge_gaps.md` for covered topics

> 1. 读取 `~/.local/share/trae-education/dashboard.json` — 检查主题状态
> 2. 读取 `~/.local/share/trae-education/student.json` — 适配学习风格
> 3. 如果指定了主题，读取 `~/.local/share/trae-education/topics/<topic>.json`（如存在）— 检查未解决的误解和之前的分数
> 4. 如果未指定主题，按以下顺序选择：首先是 `next_review <= today` 的主题，然后是 `weak` 主题，最后是 `learned` 主题
> 5. 同时检查项目本地的 `memory/knowledge_gaps.md` 以获取已涵盖的主题

### Question Loop

> 问题循环

```
Determine topic → Check for unresolved misconceptions → Ask question → Wait for answer → Evaluate → (30% chance: ask "explain your thinking") → Record result → More questions? → Score summary → Save to DB
```

## Rules

> 规则

1. **One question per message.** Never batch questions.

> 1. **每条消息只问一个问题。** 绝不批量提问。

2. **Mix formats:** Alternate between multiple-choice (4 options via `AskUserQuestion` tool) and open-ended (plain text). Use multiple-choice for factual recall, open-ended for conceptual understanding.

> 2. **混合格式：** 在选择题（通过 `AskUserQuestion` 工具提供4个选项）和开放式问题（纯文本）之间交替使用。选择题用于事实回忆，开放式问题用于概念理解。

3. **Grade fairly:** For open-ended answers, accept correct reasoning even if wording is imprecise. If partially correct, say what was right and what was missing.

> 3. **公平评分：** 对于开放式回答，即使措辞不够精确，只要推理正确就予以接受。如果部分正确，指出正确的部分和缺失的部分。

4. **Explain after every answer:** Whether right or wrong, give a brief explanation of WHY the correct answer is correct. This is the learning moment. Use WebSearch to verify your explanation. Include a source link.

> 4. **每个答案后都要解释：** 无论对错，简要解释为什么正确答案是对的。这是学习的关键时刻。使用 WebSearch 验证你的解释，并附上来源链接。

5. **Adapt difficulty:** Start medium. If the user gets 2+ right in a row, increase difficulty. If they get 2+ wrong, ease up and cover fundamentals.

> 5. **调整难度：** 从中等难度开始。如果用户连续答对2题以上，提高难度。如果连续答错2题以上，降低难度并复习基础知识。

6. **Only quiz on covered material:** NEVER ask about topics that haven't been taught yet. Check `dashboard.json` — only topics with status `weak`, `learned`, or `solid` are fair game.

> 6. **只测验已学内容：** 绝不问尚未教授的主题。检查 `dashboard.json` — 只有状态为 `weak`、`learned` 或 `solid` 的主题可以出题。

7. **Prioritize misconceptions:** If the topic file has unresolved misconceptions, craft questions that specifically test those misunderstandings FIRST.

> 7. **优先处理误解：** 如果主题文件中有未解决的误解，优先设计专门测试这些误解的问题。

8. **"Explain your thinking" check:** ~30% of correct answers, ask the student to explain WHY their answer is right. If their reasoning is wrong despite the correct answer, record it as a misconception.

> 8. **"解释你的思路"检查：** 约30%的正确答案后，要求学生解释为什么他们的答案是对的。如果推理有误尽管答案正确，将其记录为误解。

9. **Track score:** Keep a running tally (e.g., "3/5 correct"). Show final summary when the quiz ends.

> 9. **跟踪分数：** 持续记录得分（例如"3/5 正确"）。测验结束时显示最终总结。

10. **Let the user control pace:** The quiz ends when the user says stop, or after 10 questions if no limit was specified. Ask "Continue?" after every 5 questions.

> 10. **让用户控制节奏：** 当用户说停止时测验结束，如果未指定限制则在10题后结束。每5题后询问"继续吗？"。

11. **No trick questions.** Every question should teach something useful.

> 11. **不设陷阱题。** 每个问题都应教授有用的知识。

12. **Persist data after every quiz.** When the quiz ends, you MUST: (a) save quiz record to `~/.local/share/trae-education/quizzes/`, (b) update topic file in `~/.local/share/trae-education/topics/`, (c) update `dashboard.json`, (d) append to session log. This is MANDATORY.

> 12. **每次测验后持久化数据。** 测验结束时，你必须：(a) 保存测验记录，(b) 更新主题文件，(c) 更新仪表板，(d) 追加到会话日志。这是强制性的。

13. **Use AskUserQuestion for multiple-choice.** Every multiple-choice question MUST be presented via the `AskUserQuestion` tool. Plain-text alternatives are only acceptable if the tool fails.

> 13. **选择题必须使用 AskUserQuestion。** 每道选择题都必须通过 `AskUserQuestion` 工具呈现。纯文本替代方案仅在工具失败时才可接受。

## Question Format

> 问题格式

**Multiple choice — use `AskUserQuestion` tool:**

> **选择题 — 使用 `AskUserQuestion` 工具：**

For every multiple-choice question, use the `AskUserQuestion` tool so the student can select answers with arrow keys. This is MANDATORY.

> 每道选择题都必须使用 `AskUserQuestion` 工具，以便学生可以用方向键选择答案。这是强制要求。

```
AskUserQuestion({
  questions: [{
    question: "Q3 (medium): What system call creates a new socket in C?",
    header: "Q3",
    multiSelect: false,
    options: [
      { label: "a) connect()", description: "Initiates a connection to a remote address" },
      { label: "b) socket()", description: "Creates an endpoint for communication" },
      { label: "c) bind()", description: "Assigns an address to a socket" },
      { label: "d) listen()", description: "Marks a socket as passive, waiting for connections" }
    ]
  }]
})
```

**Rules for AskUserQuestion quiz options:**

> **AskUserQuestion 测验选项的规则：**

- Always provide exactly 4 options for multiple choice
- Randomize correct answer position
- Write short, educational descriptions for each option
- The `header` field should be the question number (e.g., "Q1", "Q2")
- If the student selects "Other" (custom input), treat it as an open-ended answer

> - 选择题始终提供恰好4个选项
> - 随机化正确答案的位置
> - 为每个选项编写简短的教育性描述
> - `header` 字段应为题号（例如 "Q1"、"Q2"）
> - 如果学生选择"Other"（自定义输入），将其视为开放式回答

**Open-ended — use plain text:**

> **开放式问题 — 使用纯文本：**

```
Q4 (medium): In your own words, explain why FTP uses two separate TCP connections instead of one.
```

## After Each Answer

> 每次回答后

```
Correct! [or] Not quite.

[Brief explanation of the correct answer and why it matters]

Score: 3/4
```

If the student got it wrong, record the misconception immediately in the topic file.

> 如果学生答错了，立即在主题文件中记录该误解。

## Score Summary & DB Update

> 分数总结与数据库更新

At the end of the quiz:

> 测验结束时：

**1. Show summary:**

> **1. 显示总结：**

```
── Quiz Complete ──────────────────
Topic: [topic]
Score: 7/10 (70%)
Depth: [surface → working] (promoted!)

Strong areas: [what they got right]
Review these: [concepts they struggled with]
Misconceptions found: [list any new ones]
Next review: [calculated date]
───────────────────────────────────
```

**2. Save quiz record** to `~/.local/share/trae-education/quizzes/[date]_[topic-slug].json`

> **2. 保存测验记录**到 `~/.local/share/trae-education/quizzes/[date]_[topic-slug].json`

**3. Update topic file** `~/.local/share/trae-education/topics/[topic-slug].json`:
- Update `quiz_scores` array, `last_reviewed`, `status`, `depth`
- Add any new misconceptions
- Recalculate `next_review` using spaced repetition:
  - Score >=80%: double `review_interval_days`
  - Score <50%: reset interval to 1 day, demote to `weak`
  - Score 50-79%: keep current interval

> **3. 更新主题文件** `~/.local/share/trae-education/topics/[topic-slug].json`：
> - 更新 `quiz_scores` 数组、`last_reviewed`、`status`、`depth`
> - 添加任何新的误解
> - 使用间隔重复算法重新计算 `next_review`：
>   - 分数 >=80%：将 `review_interval_days` 翻倍
>   - 分数 <50%：将间隔重置为1天，降级为 `weak`
>   - 分数 50-79%：保持当前间隔

**4. Update dashboard** `~/.local/share/trae-education/dashboard.json`

> **4. 更新仪表板** `~/.local/share/trae-education/dashboard.json`

**5. Update project-local** `memory/knowledge_gaps.md` if it exists.

> **5. 更新项目本地** `memory/knowledge_gaps.md`（如存在）。

**6. Append to session log** `~/.local/share/trae-education/sessions/[date].jsonl`

> **6. 追加到会话日志** `~/.local/share/trae-education/sessions/[date].jsonl`

## Priority Order for Questions

> 问题优先级顺序

1. **Unresolved misconceptions** on the topic (highest priority)
2. Topics marked **Weak** in dashboard
3. Topics marked **Learned** with `next_review <= today`
4. Topics marked **Learned** that haven't been verified at `working` depth
5. Topics marked **Solid** — for reinforcement

> 1. 该主题的**未解决误解**（最高优先级）
> 2. 仪表板中标记为 **Weak** 的主题
> 3. 标记为 **Learned** 且 `next_review <= today` 的主题
> 4. 标记为 **Learned** 但尚未在 `working` 深度验证的主题
> 5. 标记为 **Solid** 的主题 — 用于巩固

## Integration with Other Skills

> 与其他技能的集成

- **`ascii`** — if a question involves a visual concept and the student got it wrong, offer to illustrate it
- **`challenge`** — for hands-on practice after quiz identifies weak areas
- **`progress`** — student can check their overall dashboard
- **`save-progress`** — quiz results are auto-saved, but student can explicitly save mid-session

> - **`ascii`** — 如果问题涉及视觉概念且学生答错，提议用图示说明
> - **`challenge`** — 测验发现薄弱环节后，用于动手练习
> - **`progress`** — 学生可以查看整体仪表板
> - **`save-progress`** — 测验结果会自动保存，但学生可以在会话中显式保存
