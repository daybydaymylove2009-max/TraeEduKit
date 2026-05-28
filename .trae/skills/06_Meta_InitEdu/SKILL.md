---
name: "init-edu"
description: "Initialize educational environment. Invoke when starting a new learning project or study folder — sets up global education DB, student profile, teaching rules, and project-local tracking."
dependencies: []
---

# Init Edu — Initialize Educational Environment

> # 初始化教育 — 初始化教育环境

Sets up the educational environment for a new learning project. Creates the global education DB, student profile, teaching rules, and project-local tracking files.

> 为新的学习项目设置教育环境。创建全局教育数据库、学生档案、教学规则和项目本地追踪文件。

## What It Creates

> ## 创建内容

### Global Education DB (`~/.local/share/trae-education/`)

> ### 全局教育数据库 (`~/.local/share/trae-education/`)

```
~/.local/share/trae-education/
├── student.json          # Student profile
├── dashboard.json        # Learning dashboard
├── docs/                 # Saved explanations and lessons
├── topics/               # Topic tracking files
├── quizzes/              # Quiz records
└── sessions/             # Session logs
```

### Project-Local Files

> ### 项目本地文件

```
<project-root>/
├── docs/                 # Project-local docs
└── memory/
    └── knowledge_gaps.md # Tracked knowledge gaps
```

## Process

> ## 流程

### Step 1: Create Global DB Directory Structure

> ### 第 1 步：创建全局数据库目录结构

Create directories if they don't exist:

> 如果目录不存在则创建：

```bash
mkdir -p ~/.local/share/trae-education/{docs,topics,quizzes,sessions}
```

### Step 2: Create Student Profile

> ### 第 2 步：创建学生档案

Create `~/.local/share/trae-education/student.json`:

> 创建 `~/.local/share/trae-education/student.json`：

```json
{
  "name": "Learner",
  "age": "adult",
  "level": "beginner",
  "known_subjects": [],
  "learning_style": ["examples_first", "analogies"],
  "frustrations": [],
  "goals": [
    {
      "goal": "Learn",
      "deadline": null
    }
  ],
  "interests": [],
  "teacher_persona": "friendly older friend"
}
```

**If the file already exists, ask the student if they want to update it.** Show the current profile and ask what they'd like to change.

> **如果文件已存在，询问学生是否要更新。** 显示当前档案并询问他们想更改什么。

### Step 3: Create Dashboard

> ### 第 3 步：创建仪表板

Create `~/.local/share/trae-education/dashboard.json`:

> 创建 `~/.local/share/trae-education/dashboard.json`：

```json
{
  "last_session": "[today's date]",
  "current_topic": "",
  "total_quizzes": 0,
  "average_score": 0,
  "stats": {
    "weak": 0,
    "learned": 0,
    "solid": 0
  },
  "topics": {}
}
```

**If the file already exists, keep it.** Don't overwrite existing progress.

> **如果文件已存在，保留它。** 不要覆盖现有进度。

### Step 4: Create Project-Local Files

> ### 第 4 步：创建项目本地文件

Create `memory/knowledge_gaps.md`:

> 创建 `memory/knowledge_gaps.md`：

```markdown
# Knowledge Gaps

> # 知识差距

## Topics Studied

> ## 已学习主题

(No topics yet — start learning and they'll appear here)

## Weak Areas

> ## 薄弱领域

(None yet)

## Misconceptions

> ## 误解

(None yet)

## Review Schedule

> ## 复习计划

(No reviews scheduled yet)
```

Create `docs/` directory if it doesn't exist.

> 如果 `docs/` 目录不存在则创建。

### Step 5: Welcome Message

> ### 第 5 步：欢迎消息

```
╔══════════════════════════════════════════════════════╗
║            🎓 Educational Environment Ready!         ║
╠══════════════════════════════════════════════════════╣
║                                                      ║
║  ✅ Global DB created at:                            ║
║     ~/.local/share/trae-education/                   ║
║                                                      ║
║  ✅ Student profile initialized                      ║
║  ✅ Dashboard created                                ║
║  ✅ Project-local tracking set up                    ║
║                                                      ║
╠══════════════════════════════════════════════════════╣
║  🚀 Getting Started                                  ║
║  ─────────────────                                   ║
║                                                      ║
║  1. Open a source file and send a message            ║
║     → Auto-teach will analyze and annotate it        ║
║                                                      ║
║  2. Say "teach me [topic]"                           ║
║     → Get a structured lesson                        ║
║                                                      ║
║  3. Say "quiz me"                                    ║
║     → Test your understanding                        ║
║                                                      ║
║  4. Say "show progress"                              ║
║     → See your learning dashboard                    ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
```

## Rules

> ## 规则

1. **Never overwrite existing data.** If files exist, preserve them. Ask before updating.
2. **Create directories, not just files.** The directory structure must exist for other skills to work.
3. **Be welcoming.** The init experience sets the tone for the whole learning journey.
4. **Keep defaults sensible.** The default student profile should work for most beginners without modification.

> 1. **绝不覆盖现有数据。** 如果文件存在，保留它们。更新前先询问。
> 2. **创建目录，而不仅仅是文件。** 目录结构必须存在，其他技能才能工作。
> 3. **热情欢迎。** 初始化体验为整个学习旅程定下基调。
> 4. **保持默认值合理。** 默认的学生档案应该适用于大多数初学者，无需修改。
