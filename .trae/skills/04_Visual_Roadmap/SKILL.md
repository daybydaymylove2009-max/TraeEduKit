---
name: "roadmap"
description: "Generate a visual learning roadmap. Invoke when student wants a visual learning path for a goal or topic area — creates an .excalidraw diagram with color-coded topic nodes, prerequisite arrows, and milestone markers, plus a markdown companion."
dependencies: []
---

# Roadmap — Visual Learning Path

> # 路线图 — 可视化学习路径

Generates a visual learning roadmap as an `.excalidraw` diagram with color-coded topic nodes, prerequisite arrows, and milestone markers. Also creates a markdown companion with the same information in text form.

> 生成一个可视化的学习路线图，格式为 `.excalidraw` 图表，包含颜色编码的主题节点、先决条件箭头和里程碑标记。同时创建一个 Markdown 伴随文件，以文本形式提供相同的信息。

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

1. **Research the topic** using WebSearch — find standard learning paths, prerequisite chains, and recommended order
2. **Read the learner's profile** from `~/.local/share/trae-education/student.json` — adapt the roadmap to their level
3. **Read the dashboard** from `~/.local/share/trae-education/dashboard.json` — check what they already know
4. **Design the learning path** — identify topics, prerequisites, milestones
5. **Generate the .excalidraw diagram** — visual roadmap with color-coded nodes
6. **Generate the markdown companion** — same information in text form
7. **Save both files** — to project `docs/` and global `~/.local/share/trae-education/docs/`

> 1. **研究主题**——使用 WebSearch 查找标准学习路径、先决条件链和推荐顺序
> 2. **读取学习者档案**——从 `~/.local/share/trae-education/student.json`——根据其水平调整路线图
> 3. **读取仪表板**——从 `~/.local/share/trae-education/dashboard.json`——检查他们已经知道什么
> 4. **设计学习路径**——识别主题、先决条件、里程碑
> 5. **生成 .excalidraw 图表**——带有颜色编码节点的可视化路线图
> 6. **生成 Markdown 伴随文件**——以文本形式提供相同信息
> 7. **保存两个文件**——到项目 `docs/` 和全局 `~/.local/share/trae-education/docs/`

## Roadmap Design

> ## 路线图设计

### Topic Nodes

> ### 主题节点

Each topic is a rounded rectangle with:

> 每个主题是一个圆角矩形，包含：

- **Label:** Topic name
- **Color:** Based on status
  - 🟢 Green (`#4ecca3`) — already learned (solid)
  - 🟡 Yellow (`#f0c040`) — partially learned (working/learned)
  - 🔴 Red/Pink (`#e94560`) — weak/struggling
  - 🔵 Blue (`#4ea8de`) — not yet started
- **Size:** Based on importance (larger = more fundamental)

> - **标签：** 主题名称
> - **颜色：** 基于状态
>   - 🟢 绿色 (`#4ecca3`) — 已学习（扎实）
>   - 🟡 黄色 (`#f0c040`) — 部分学习（进行中/已学习）
>   - 🔴 红色/粉色 (`#e94560`) — 薄弱/困难
>   - 🔵 蓝色 (`#4ea8de`) — 尚未开始
> - **大小：** 基于重要性（越大 = 越基础）

### Prerequisite Arrows

> ### 先决条件箭头

- **Solid arrow** → hard prerequisite (must learn A before B)
- **Dashed arrow** → soft prerequisite (helpful but not required)

> - **实线箭头** → 硬性先决条件（必须先学 A 再学 B）
> - **虚线箭头** → 软性先决条件（有帮助但不是必需的）

### Milestone Markers

> ### 里程碑标记

- **Diamond shape** at key checkpoints
- **Label:** "Milestone 1: Can build X", "Milestone 2: Can explain Y"

> - 关键检查点使用**菱形标记**
> - **标签：** "里程碑 1：能构建 X"、"里程碑 2：能解释 Y"

### Layout

> ### 布局

- **Left to right** flow (prerequisites on left, advanced on right)
- **Rows** for parallel topics (can be learned in any order)
- **Columns** for sequential topics (must be learned in order)

> - **从左到右**的流向（先决条件在左，高级在右）
> - **行**用于并行主题（可以按任意顺序学习）
> - **列**用于顺序主题（必须按顺序学习）

## Excalidraw File Format

> ## Excalidraw 文件格式

Generate a valid `.excalidraw` JSON file. Key structure:

> 生成一个有效的 `.excalidraw` JSON 文件。关键结构：

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "trae-education",
  "elements": [
    {
      "type": "rectangle",
      "id": "unique-id",
      "x": 100,
      "y": 100,
      "width": 200,
      "height": 60,
      "strokeColor": "#4ea8de",
      "backgroundColor": "#4ea8de",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "roughness": 1,
      "roundness": { "type": 3 },
      "boundText": "topic-text-id",
      ...
    },
    {
      "type": "text",
      "id": "topic-text-id",
      "x": 120,
      "y": 115,
      "text": "Topic Name",
      "fontSize": 16,
      "color": "#ffffff",
      ...
    },
    {
      "type": "arrow",
      "id": "arrow-id",
      "x": 300,
      "y": 130,
      "width": 100,
      "height": 0,
      "points": [[0,0], [100, 0]],
      "startBinding": "topic1-id",
      "endBinding": "topic2-id",
      ...
    }
  ],
  "appState": {
    "viewBackgroundColor": "#1a1f36"
  }
}
```

## Markdown Companion

> ## Markdown 伴随文件

```markdown
# Learning Roadmap: [Goal]

> # 学习路线图：[目标]

## Overview
> ## 概览

[1-2 sentence description of the learning path]

## Prerequisites Check
> ## 先决条件检查

- [x] Topic A (already learned)
- [ ] Topic B (not yet started)

## Learning Path
> ## 学习路径

### Phase 1: Foundations
> ### 阶段 1：基础

1. **Topic A** — [description] (🟢 learned)
2. **Topic B** — [description] (🔵 not started)

### Phase 2: Core Skills
> ### 阶段 2：核心技能

3. **Topic C** — [description] (requires Topic A)

### Phase 3: Advanced
> ### 阶段 3：高级

4. **Topic D** — [description] (requires Topic B, C)

## Milestones
> ## 里程碑

- 🏁 Milestone 1: [checkpoint description]
- 🏁 Milestone 2: [checkpoint description]

## Estimated Time
> ## 预计时间

- Phase 1: ~[X] weeks
- Phase 2: ~[X] weeks
- Phase 3: ~[X] weeks

## Sources
> ## 来源

- [Source 1](url)
- [Source 2](url)
```

## DB Integration

> ## 数据库集成

1. Save `.excalidraw` to `docs/<goal-slug>-roadmap.excalidraw`
2. Save markdown to `docs/<goal-slug>-roadmap.md`
3. Save both to global `~/.local/share/trae-education/docs/`
4. Append to session log `~/.local/share/trae-education/sessions/[date].jsonl`
5. Update dashboard if the goal matches a tracked topic

> 1. 将 `.excalidraw` 保存到 `docs/<goal-slug>-roadmap.excalidraw`
> 2. 将 Markdown 保存到 `docs/<goal-slug>-roadmap.md`
> 3. 将两者保存到全局 `~/.local/share/trae-education/docs/`
> 4. 追加到会话日志 `~/.local/share/trae-education/sessions/[date].jsonl`
> 5. 如果目标与已跟踪的主题匹配，更新仪表板

## Rules

> ## 规则

- **Research before designing.** Use WebSearch to find authoritative learning paths.
- **Adapt to the learner.** Skip topics they already know. Focus on gaps.
- **Keep it realistic.** Don't overwhelm with too many topics at once.
- **Show progress.** Color-code based on what they've already learned.
- **Include sources.** Every recommendation should link to a source.
- **Max 20 topic nodes.** If the path is longer, break it into phases.

> - **先研究再设计。** 使用 WebSearch 查找权威的学习路径。
> - **适应学习者。** 跳过他们已经知道的主题。专注于差距。
> - **保持现实。** 不要一次用太多主题让人不知所措。
> - **展示进度。** 根据他们已经学过的内容进行颜色编码。
> - **包含来源。** 每个建议都应链接到来源。
> - **最多20个主题节点。** 如果路径更长，将其分为阶段。
