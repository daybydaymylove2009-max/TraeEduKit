---
name: "ascii"
description: "DEFAULT diagram skill — simplest tier. Invoke when user wants a quick visual diagram, or when suggesting a quick inline visual. Creates ASCII art rendered inline in terminal. Escalate to excalidraw for complex static diagrams (5+ components). Escalate to demo for animated/dynamic concepts."
dependencies: []
---

# ASCII

> ASCII 图表

Create ASCII art diagrams with detailed educational explanations. All output is pure Unicode box-drawing art — renders in any modern terminal, no external tools needed.

> 创建带有详细教育解释的 ASCII 艺术图表。所有输出均为纯 Unicode 制表符艺术 — 可在任何现代终端中渲染，无需外部工具。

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

## Style Selection

> 风格选择

| Concept Type | Style | Example Use |
|-------------|-------|-------------|
| Time-ordered (protocol flows, request/response) | Sequence diagram | TCP handshake, HTTP request |
| States/decisions (transitions, branching) | Flowchart | Connection lifecycle, error handling |
| Byte-level/structural (memory, packets, formats) | RFC-style grid or table | TCP header, packet layout |
| Relationships/architecture (components, deps) | Box-and-line with layers | System architecture, module deps |
| Comparisons (A vs B) | Side-by-side or before/after | Active vs passive mode |
| Hierarchies (trees, org charts) | Tree with branches | Directory structure, class hierarchy |

> | 概念类型 | 风格 | 使用示例 |
> |---------|------|---------|
> | 时序型（协议流程、请求/响应） | 时序图 | TCP 握手、HTTP 请求 |
> | 状态/决策型（转换、分支） | 流程图 | 连接生命周期、错误处理 |
> | 字节级/结构型（内存、数据包、格式） | RFC 风格网格或表格 | TCP 头部、数据包布局 |
> | 关系/架构型（组件、依赖） | 带层次的方框连线图 | 系统架构、模块依赖 |
> | 对比型（A 对比 B） | 并排或前后对比 | 主动模式 vs 被动模式 |
> | 层次型（树、组织图） | 带分支的树形图 | 目录结构、类层次 |

## Character Toolkit

> 字符工具包

**Visual hierarchy through line weight:**

> **通过线宽实现视觉层次：**

| Weight | Characters | Use For |
|--------|-----------|---------|
| Double | `═ ║ ╔ ╗ ╚ ╝ ╠ ╣ ╦ ╩ ╬` | Outer boundaries, system borders, emphasis |
| Single | `─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼` | Standard boxes, connections |
| Rounded | `╭ ╮ ╰ ╯` | Softer/informal elements |
| Dashed | `┄ ┆` or `- - -` | Optional, conditional, weak relationships |
| Heavy | `━ ┃ ┏ ┓ ┗ ┛` | Bold emphasis |

> | 线宽 | 字符 | 用途 |
> |------|------|------|
> | 双线 | `═ ║ ╔ ╗ ╚ ╝ ╠ ╣ ╦ ╩ ╬` | 外边界、系统边框、强调 |
> | 单线 | `─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼` | 标准方框、连接线 |
> | 圆角 | `╭ ╮ ╰ ╯` | 柔和/非正式元素 |
> | 虚线 | `┄ ┆` 或 `- - -` | 可选、条件性、弱关系 |
> | 粗线 | `━ ┃ ┏ ┓ ┗ ┛` | 粗体强调 |

**Arrows:** `→ ← ↑ ↓ ↔` standard, `▶ ◀ ▲ ▼` filled, `⇒ ⇐` double

> **箭头：** `→ ← ↑ ↓ ↔` 标准，`▶ ◀ ▲ ▼` 实心，`⇒ ⇐` 双线

**Fill/shading:** `░` light, `▒` medium, `▓` dark, `█` full

> **填充/阴影：** `░` 浅色，`▒` 中色，`▓` 深色，`█` 全填充

**Elision:** `⋮` vertical omission, `⋯` horizontal omission

> **省略：** `⋮` 垂直省略，`⋯` 水平省略

## Style Recipes

> 风格模板

### Sequence Diagram

> 时序图

```text
  Client              Server
    │                    │
    │   SYN (seq=x)      │
    │───────────────────▶│
    │                    │
    │  SYN-ACK (seq=y)   │
    │◀───────────────────│
    │                    │
```

### Flowchart

> 流程图

```text
  ┌─────────┐
  │  Start  │
  └────┬────┘
       │
       ▼
  condition? ──no──▶ Action B
       │                 │
      yes                │
       ▼                 │
  Action A               │
       │                 │
       ◀─────────────────┘
```

### RFC-Style Protocol Header

> RFC 风格协议头部

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

### Architecture / Layer Diagram

> 架构 / 分层图

```text
╔═══════════════════════════════╗
║      Presentation Layer       ║
║  ┌────────┐    ┌───────────┐  ║
║  │  CLI   │    │  REST API │  ║
║  └───┬────┘    └─────┬─────┘  ║
╠══════╪════════════════╪═══════╣
║      ▼   Service Layer▼       ║
║  ┌────────────────────────┐   ║
║  │      Core Logic        │   ║
║  └───────────┬────────────┘   ║
╚══════════════╪════════════════╝
               ▼
         ┌──────────┐
         │ Database │
         └──────────┘
```

## Process

> 流程

1. **Analyze** the concept — what type of information is it?
2. **Pick style** using the selection table
3. **Create the diagram** in a `text` code block:
   - Max width 78 characters
   - Generous whitespace — padding inside boxes
   - Standardize box widths where possible
   - Center vertical connectors under boxes
   - Break complex concepts into multiple smaller diagrams
4. **Research the concept** using WebSearch before creating the diagram — verify accuracy. Include source links.
5. **Write educational explanation:**
   - **What it shows** — walk through the diagram
   - **Why it works this way** — reasoning behind the design
   - **Key concepts** — define terms that might be new
   - **Common pitfalls** — what people often misunderstand
   - **Sources** — links to official docs, RFCs, or standards used
6. **Save to docs/** — automatically save the diagram and explanation to `docs/<concept-name>.md` for future reference.

> 1. **分析**概念 — 它是什么类型的信息？
> 2. **选择风格**，使用选择表格
> 3. **创建图表**，放在 `text` 代码块中：
>    - 最大宽度78个字符
>    - 充足的空白 — 方框内留有内边距
>    - 尽可能统一方框宽度
>    - 垂直连接线居中于方框下方
>    - 将复杂概念拆分为多个较小的图表
> 4. **研究概念**，在创建图表前使用 WebSearch — 验证准确性，附上来源链接。
> 5. **编写教育性解释：**
>    - **展示了什么** — 逐步讲解图表
>    - **为什么这样工作** — 设计背后的原因
>    - **关键概念** — 定义可能陌生的术语
>    - **常见误区** — 人们经常误解的地方
>    - **来源** — 官方文档、RFC 或所用标准的链接
> 6. **保存到 docs/** — 自动将图表和解释保存到 `docs/<concept-name>.md` 以供将来参考。

## Quality Rules

> 质量规则

- Never mix pure ASCII (`+ - |`) with Unicode box-drawing in the same diagram
- Align everything carefully — misaligned ASCII art is worse than no diagram
- Use 2+ space gaps between unrelated elements
- Keep consistent arrow lengths in sequence diagrams
- If a diagram exceeds ~40 lines or ~10 nodes, split it up

> - 绝不在同一图表中混合纯 ASCII（`+ - |`）和 Unicode 制表符
> - 仔细对齐所有内容 — 未对齐的 ASCII 图比没有图更糟糕
> - 不相关元素之间使用2个以上空格间隔
> - 时序图中保持箭头长度一致
> - 如果图表超过约40行或约10个节点，请拆分

## DB Integration

> 数据库集成

After creating the diagram and explanation:

> 创建图表和解释后：

1. **Save to project-local** `docs/<concept-name>.md`
2. **Save to global** `~/.local/share/trae-education/docs/<concept-name>.md`
3. **Append to session log** `~/.local/share/trae-education/sessions/[date].jsonl`:
   ```jsonl
   {"time": "[now]", "event": "ascii", "topic": "[concept-slug]", "saved_to": "global|project|both"}
   ```
4. If the concept corresponds to a tracked topic, update `last_reviewed` in its topic file

> 1. **保存到项目本地** `docs/<concept-name>.md`
> 2. **保存到全局** `~/.local/share/trae-education/docs/<concept-name>.md`
> 3. **追加到会话日志** `~/.local/share/trae-education/sessions/[date].jsonl`：
> 4. 如果概念对应一个已跟踪的主题，更新其主题文件中的 `last_reviewed`

## Integration with Other Skills

> 与其他技能的集成

- **`quiz-me`** — if a student gets a visual concept wrong during a quiz, suggest illustrating it
- **`challenge`** — challenges may need diagrams as part of the answer
- **`progress`** — diagrams count toward topic engagement

> - **`quiz-me`** — 如果学生在测验中答错了视觉概念，建议用图示说明
> - **`challenge`** — 挑战可能需要图表作为答案的一部分
> - **`progress`** — 图表计入主题参与度
