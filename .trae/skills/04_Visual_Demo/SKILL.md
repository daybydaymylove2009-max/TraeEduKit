---
name: "demo"
description: "Create interactive animated visualizations. Invoke when concept needs ANIMATION or INTERACTIVITY to be understood — step-by-step protocol flows, sorting algorithm traces, state machine transitions, or anything where static images fall short. Generates self-contained .html file. For static diagrams use ascii or excalidraw."
dependencies: []
---

# Demo — Interactive Animated Diagrams

> Demo — 交互式动画图表

Generate `.html` files with animated, interactive visualizations. Uses a template with built-in engine, drawing library, and Preact UI — you only write the steps and draw functions.

> 生成带有动画和交互式可视化的 `.html` 文件。使用内置引擎、绘图库和 Preact UI 的模板——你只需编写步骤和绘图函数。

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

## When to Use This

> ## 何时使用此技能

| `demo` | `excalidraw` | `ascii` |
|-----------|---------------|----------|
| Needs animation (packets moving, sort steps) | Complex but static | Quick inline terminal visual |
| Step-by-step walkthrough with play/pause | Student wants to edit/rearrange | Simple sequence or flowchart |
| Timing matters (race conditions, event loops) | Diagram will be exported as image | Just needs a quick look |

> | `demo` | `excalidraw` | `ascii` |
> |-----------|---------------|----------|
> | 需要动画（数据包移动、排序步骤） | 复杂但静态 | 快速的终端内联可视化 |
> | 带播放/暂停的分步演示 | 学生想要编辑/重新排列 | 简单的序列或流程图 |
> | 时序重要（竞态条件、事件循环） | 图表将导出为图片 | 只需快速查看 |

## Template Architecture

> ## 模板架构

The template at `skills/demo/template.html` ships with:

> `skills/demo/template.html` 中的模板附带：

| Layer | Technology | What it provides |
|-------|-----------|-----------------|
| **UI** | Preact + HTM (CDN) | Reactive controls, step navigation, keyboard shortcuts |
| **Styling** | Bootstrap 5 + Icons (CDN) + custom dark theme | Pretty buttons, icons, responsive layout |
| **Canvas** | Native Canvas 2D + drawing library | Drawing helpers, animation math, color theming |
| **Engine** | Built into template | Animation loop, step progression, speed control |

> | 层级 | 技术 | 提供的功能 |
> |-------|-----------|-----------------|
> | **UI** | Preact + HTM (CDN) | 响应式控件、步骤导航、键盘快捷键 |
> | **样式** | Bootstrap 5 + Icons (CDN) + 自定义暗色主题 | 美观的按钮、图标、响应式布局 |
> | **画布** | 原生 Canvas 2D + 绘图库 | 绘图辅助、动画数学、颜色主题 |
> | **引擎** | 内置于模板 | 动画循环、步骤推进、速度控制 |

**You only fill in the content section** between `__CONTENT_START__` and `__CONTENT_END__`.

> **你只需填写** `__CONTENT_START__` 和 `__CONTENT_END__` 之间的内容部分。

## Process

> ## 流程

1. **Research the concept** using WebSearch — verify accuracy
2. **Read the template** at `skills/demo/template.html`
3. **Copy the template** to `docs/<concept-name>.html`
4. **Replace placeholders:**
   - `__TITLE__` → concept name
   - `__SUBTITLE__` → one-line description
   - `__SOURCE_HTML__` → source link
   - `__CUSTOM_CSS__` → any concept-specific CSS (usually empty)
5. **Replace the content section** with your STEPS array and optional drawBackground/drawOverlay functions
6. **Save** and tell the student how to open it

> 1. **研究概念**——使用 WebSearch 验证准确性
> 2. **阅读模板**——位于 `skills/demo/template.html`
> 3. **复制模板**——到 `docs/<concept-name>.html`
> 4. **替换占位符：**
>    - `__TITLE__` → 概念名称
>    - `__SUBTITLE__` → 一行描述
>    - `__SOURCE_HTML__` → 来源链接
>    - `__CUSTOM_CSS__` → 任何概念特定的 CSS（通常为空）
> 5. **替换内容部分**——用你的 STEPS 数组和可选的 drawBackground/drawOverlay 函数
> 6. **保存**并告诉学生如何打开它

## What You Write: The STEPS Array

> ## 你需要编写的：STEPS 数组

```javascript
const STEPS = [
  {
    title: "Short step name",
    explain: "What's happening.",
    draw(ctx, progress, W, H, stepIndex) {
      drawArrow(ctx, x1, y1, x2, y2, opts);
      drawMovingPacket(ctx, x1, y1, x2, y2, progress, 'SYN');
    },
    drawResult(ctx, W, H, stepIndex) {
      drawArrow(ctx, x1, y1, x2, y2, opts);
    }
  },
];
```

**IMPORTANT — `draw` vs `drawResult`:**

> **重要——`draw` 与 `drawResult` 的区别：**

- `draw()` renders the full animation including transient elements
- `drawResult()` renders ONLY what should stay visible after the step is done
- **Always define `drawResult`** for steps that have transient animated elements

> - `draw()` 渲染完整的动画，包括瞬态元素
> - `drawResult()` 仅渲染步骤完成后应保持可见的内容
> - 对于包含瞬态动画元素的步骤，**务必定义 `drawResult`**

### Optional: drawBackground(ctx, W, H)

> ### 可选：drawBackground(ctx, W, H)

Static elements drawn every frame behind everything.

> 每帧在所有内容之后绘制的静态元素。

### Optional: drawOverlay(ctx, W, H, currentStep, progress)

> ### 可选：drawOverlay(ctx, W, H, currentStep, progress)

Drawn on top every frame.

> 每帧绘制在最顶层。

## Drawing Library Reference

> ## 绘图库参考

### Shapes

> ### 形状

```javascript
drawBox(ctx, x, y, w, h, { fill, stroke, lineWidth, radius, opacity })
drawCircle(ctx, x, y, r, { fill, stroke, lineWidth, opacity })
drawDiamond(ctx, cx, cy, w, h, { fill, stroke, lineWidth, opacity })
```

### Text

> ### 文本

```javascript
drawText(ctx, text, x, y, { size, weight, fillColor, align, baseline, maxWidth, opacity })
drawPill(ctx, text, x, y, { fill, textColor, size, px, py })
```

### Lines & Arrows

> ### 线条与箭头

```javascript
drawArrow(ctx, x1, y1, x2, y2, { strokeColor, lineWidth, headSize, dash, opacity })
drawDashedLine(ctx, x1, y1, x2, y2, { strokeColor, lineWidth, dash, opacity })
drawLine(ctx, x1, y1, x2, y2, { strokeColor, lineWidth, opacity })
drawCurvedArrow(ctx, x1, y1, cpx, cpy, x2, y2, { strokeColor, lineWidth, headSize, opacity })
```

### Animation

> ### 动画

```javascript
drawMovingPacket(ctx, x1, y1, x2, y2, progress, label, { fill, textColor, size, width, height })
withGlow(ctx, drawFn, glowColor, blur)
pulse(time, speed)
```

### Math

> ### 数学

```javascript
lerp(a, b, t)
easeInOut(t)
easeOut(t)
easeIn(t)
clamp(val, min, max)
subProgress(progress, start, end)
```

### Colors (CSS variables)

> ### 颜色（CSS 变量）

```javascript
color('--node-a')    // #4ea8de — client/source
color('--node-b')    // #4ecca3 — server/destination
color('--node-c')    // #f0c040 — intermediary
color('--data')      // #c084fc — packets/data
color('--accent')    // #e94560 — highlights
color('--success')   // #4ecca3
color('--warning')   // #f0c040
color('--error')     // #e94560
color('--info')      // #4ea8de
color('--text')      // #f0f0f5
color('--text-muted')// #8b8fa3
color('--surface')   // #1a1f36
color('--primary')   // #0f3460
```

## Layout Guidelines

> ## 布局指南

- **Use relative positions:** `W * 0.25` not `200`. Responsive by default.
- **Actor positions:** 2 actors → `W * 0.25`, `W * 0.75`. 3 actors → `W * 0.2`, `W * 0.5`, `W * 0.8`.
- **Vertical flow:** Start at `H * 0.1`, gaps of `H * 0.08` between rows.
- **5-15 steps** is the sweet spot.

> - **使用相对位置：** `W * 0.25` 而非 `200`。默认响应式。
> - **参与者位置：** 2 个参与者 → `W * 0.25`、`W * 0.75`。3 个参与者 → `W * 0.2`、`W * 0.5`、`W * 0.8`。
> - **垂直流向：** 从 `H * 0.1` 开始，行间距 `H * 0.08`。
> - **5-15 个步骤**是最佳范围。

## DB Integration

> ## 数据库集成

1. Save `.html` file to `docs/<concept-name>.html`
2. Save/update explanation in `docs/<concept-name>.md`
3. Save to global docs at `~/.local/share/trae-education/docs/<concept-name>.html`
4. Append to session log `~/.local/share/trae-education/sessions/[date].jsonl`
5. If tracked topic, update `last_reviewed`

> 1. 将 `.html` 文件保存到 `docs/<concept-name>.html`
> 2. 在 `docs/<concept-name>.md` 中保存/更新说明
> 3. 保存到全局文档 `~/.local/share/trae-education/docs/<concept-name>.html`
> 4. 追加到会话日志 `~/.local/share/trae-education/sessions/[date].jsonl`
> 5. 如果是已跟踪的主题，更新 `last_reviewed`
