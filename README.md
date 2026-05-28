<div align="center">

# TraeEduKit

**Production-Grade Programming Education Skills for Trae IDE**

**面向 Trae IDE 的生产级编程教育技能套件**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Trae IDE](https://img.shields.io/badge/IDE-Trae-green.svg)](https://trae.ai/)

[English](#english) | [中文](#中文)

</div>

---

<a id="english"></a>

## What is TraeEduKit?

TraeEduKit transforms your Trae IDE into a **personal programming tutor** with structured analysis, spaced repetition, and knowledge tracking — not just code completion.

When you open a source file and ask for help, TraeEduKit automatically:

1. **Analyzes** your code with flowcharts and concept maps
2. **Annotates** your source file with learning comments (correct style for 30+ languages)
3. **Quizzes** you with 3 embedded questions (SM-2 spaced repetition)
4. **Tracks** your knowledge in a local education database
5. **Suggests** what to learn next

### Why TraeEduKit?

| Problem | TraeEduKit Solution |
|---------|-------------------|
| Read code, forget next day | SM-2 spaced repetition schedules review |
| Don't know what you don't know | Concept maps reveal knowledge gaps |
| No one to ask questions | Embedded quizzes test understanding |
| AI gives answers, not understanding | Socratic method: hints, not solutions |
| Comments break code | 3-layer smart detection for 30+ languages |

---

## Architecture

```
TraeEduKit/
├── .trae/
│   ├── rules/
│   │   └── project_rules.md          # AI behavior rules
│   └── skills/
│       ├── 01_Core_UniversalTeacher/  # Core teaching engine
│       ├── 02_Learn_AutoTeach/        # ⭐ Core: Auto-analysis pipeline
│       ├── 02_Learn_TeachMe/          # Structured lessons
│       ├── 03_Practice_QuizMe/        # Adaptive quizzes (SM-2)
│       ├── 03_Practice_Challenge/     # Coding exercises
│       ├── 03_Practice_Flashcards/    # Anki-style flashcards
│       ├── 04_Visual_Ascii/           # ASCII diagrams
│       ├── 04_Visual_Demo/            # Interactive animations
│       ├── 04_Visual_Roadmap/         # Learning roadmaps
│       ├── 05_Track_Progress/         # Knowledge dashboard
│       ├── 05_Track_SaveProgress/     # Save progress
│       ├── 05_Track_Summary/          # Session summary
│       ├── 06_Meta_InitEdu/           # Initialize education DB
│       └── scripts/                   # Reliability toolchain
│           ├── checkpoint.py          # State machine (resume on interrupt)
│           ├── save_analysis.py       # Transaction-safe DB writes
│           ├── spaced_repetition.py   # SM-2 algorithm engine
│           ├── db_manager.py          # DB validate/backup/restore
│           ├── validate_pipeline.py   # 69-item end-to-end validation
│           └── validate_skills.py     # Skill file structure check
├── docs/                              # Documentation
└── examples/                          # Example outputs
```

---

## Quick Start

### Prerequisites

- [Trae IDE](https://trae.ai/) installed
- Python 3.8+

### Installation

1. Clone this repository into your project:
```bash
cd your-project
git clone https://github.com/YOUR_USERNAME/TraeEduKit.git .trae
```

Or copy the `.trae` folder into your project root.

2. Initialize the education database:
```bash
python .trae/skills/scripts/db_manager.py init
```

3. Open a source file in Trae IDE and send any message — the AutoTeach skill will activate.

### Verify Installation

```bash
python .trae/skills/scripts/validate_pipeline.py --project-dir .
```

Expected output: `📊 Results: 69/69 passed, 0 failed, 0 warnings`

---

## Core Features

### 1. AutoTeach Pipeline (7 Steps with Checkpoints)

The core skill runs a 7-step pipeline with **checkpoint state machine** — if interrupted, it resumes from where it left off:

| Step | Action | Checkpoint |
|------|--------|-----------|
| 1 | Read file + check DB | ✅ Verified |
| 2 | Analyze + flowchart + concept map + annotate | ✅ Verified |
| 3 | Write annotations to source file | ✅ Verified |
| 4 | Embedded mini quiz (3 questions) | ✅ Verified |
| 5 | Error analysis or code change analysis | ✅ Verified |
| 6 | Save to education DB (MANDATORY) | ✅ Verified |
| 7 | Suggest next step | ✅ Verified |

### 2. SM-2 Spaced Repetition

Not a simple "+1 day" schedule. Implements the real SM-2 algorithm:

- **Easiness Factor** (1.3–2.5+): Adapts to your learning speed
- **Quality Rating** (0–5): Based on quiz performance
- **Interval Growth**: 1 day → 6 days → 6×EF days → exponential
- **Reset on Forget**: Quality < 3 resets to day 1

### 3. 3-Layer Comment Style Detection

| Layer | Method | Coverage |
|-------|--------|----------|
| 1 | File extension | 30+ languages |
| 2 | Content/shebang disambiguation | `.h`, `.m`, `.s`, no extension |
| 3 | Safe default | `#` (most widely understood) |

Never breaks code with wrong comment syntax again.

### 4. Transaction-Safe Data Persistence

- **Atomic writes**: Write `.tmp` → verify → rename (no partial files)
- **Backup before overwrite**: `.bak` copies kept
- **Automatic rollback**: On failure, restores original files
- **6-location save**: Global docs, local docs, topic JSON, dashboard, session log, knowledge gaps

---

## Supported Languages

Rust, Python, JavaScript, TypeScript, C, C++, Java, Go, Ruby, Swift, Kotlin, Dart, Lua, Haskell, MATLAB, Erlang, Fortran, Elixir, R, Perl, Shell, SQL, HTML, CSS, Zig, Assembly, Lisp/Clojure, PowerShell, and more.

---

## Skill Catalog

| Category | Skill | Description |
|----------|-------|-------------|
| Core | UniversalTeacher | Adaptive teaching engine with level calibration |
| Learn | AutoTeach | ⭐ Auto-analyze code + flowchart + quiz + save |
| Learn | TeachMe | Structured lessons on any topic |
| Practice | QuizMe | Adaptive quizzes with SM-2 scheduling |
| Practice | Challenge | Hands-on coding exercises |
| Practice | Flashcards | Anki-style flashcard generation |
| Visual | Ascii | ASCII diagrams for concepts |
| Visual | Demo | Interactive HTML animations |
| Visual | Roadmap | Visual learning path |
| Track | Progress | Knowledge dashboard |
| Track | SaveProgress | Mid-session checkpoint |
| Track | Summary | End-of-session recap |
| Meta | InitEdu | Initialize education database |

---

## How It Works

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│ Open Source  │────▶│ AutoTeach    │────▶│ Annotations  │
│ File in IDE  │     │ 7-Step       │     │ Written to   │
│              │     │ Pipeline     │     │ Source File  │
└─────────────┘     └──────┬───────┘     └──────────────┘
                           │
                    ┌──────▼───────┐
                    │  SM-2 Quiz   │
                    │  + Knowledge │
                    │  Tracking    │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │  Education   │
                    │  Database    │
                    │  (Local)     │
                    └──────────────┘
```

---

## Contributing

Contributions are welcome! Areas of particular interest:

- **More language strategies** — Add analysis patterns for your favorite language
- **Quiz question templates** — Improve question quality and variety
- **Visualization improvements** — Better flowcharts and concept maps
- **Bug reports** — Run `validate_pipeline.py` and report failures
- **Documentation** — Translations, examples, tutorials

Please read [CONTRIBUTING.md](docs/CONTRIBUTING.md) for guidelines.

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

## Acknowledgments

- SM-2 algorithm by [Piotr Woźniak](https://supermemo.guru/wiki/SuperMemo_1.0_for_DOS_(1987)#Algorithm_SM-2)
- Inspired by [Anki](https://apps.ankiweb.net/) spaced repetition system
- Built for [Trae IDE](https://trae.ai/) by ByteDance

---

<a id="中文"></a>

## TraeEduKit 是什么？

TraeEduKit 把你的 Trae IDE 变成**私人编程导师**——不只是代码补全，还有结构化分析、间隔重复和知识追踪。

当你打开源文件并提问时，TraeEduKit 自动：

1. **分析**你的代码，生成流程图和知识点图
2. **注释**你的源文件（支持 30+ 语言的正确注释风格）
3. **测验**你 3 道内嵌题（SM-2 间隔重复）
4. **追踪**你的知识到本地教育数据库
5. **建议**下一步学什么

### 为什么用 TraeEduKit？

| 问题 | TraeEduKit 解决方案 |
|------|-------------------|
| 看了代码，第二天就忘 | SM-2 间隔重复安排复习 |
| 不知道自己不知道什么 | 知识点图揭示知识盲区 |
| 没人可以问问题 | 内嵌测验检验理解 |
| AI 给答案，不给理解 | 苏格拉底方法：给提示，不给答案 |
| 注释写错风格代码就崩 | 3 层智能检测 30+ 语言注释风格 |

---

## 快速开始

### 安装

1. 克隆到你的项目中：
```bash
cd your-project
git clone https://github.com/YOUR_USERNAME/TraeEduKit.git .trae
```

2. 初始化教育数据库：
```bash
python .trae/skills/scripts/db_manager.py init
```

3. 在 Trae IDE 中打开源文件，发送任意消息——AutoTeach 技能自动激活。

### 验证安装

```bash
python .trae/skills/scripts/validate_pipeline.py --project-dir .
```

预期输出：`📊 Results: 69/69 passed, 0 failed, 0 warnings`

---

## 核心特性

### 1. AutoTeach 流水线（7 步 + 检查点）

核心技能运行 7 步流水线，带**检查点状态机**——中断后可从断点续传。

### 2. SM-2 间隔重复

不是简单的"+1天"。实现了真正的 SM-2 算法：难度因子 1.3–2.5+，质量评分 0–5，间隔指数增长。

### 3. 3 层注释风格检测

第 1 层：文件扩展名（30+ 语言）→ 第 2 层：内容/shebang 消歧 → 第 3 层：安全默认。再也不会用错注释风格。

### 4. 事务安全数据持久化

原子写入、备份、自动回滚——6 个位置同时保存，失败不丢数据。

---

## 贡献

欢迎贡献！特别感兴趣的领域：

- **更多语言策略** — 为你喜欢的语言添加分析模式
- **测验题模板** — 提高题目质量和多样性
- **可视化改进** — 更好的流程图和知识点图
- **Bug 报告** — 运行 `validate_pipeline.py` 报告失败
- **文档** — 翻译、示例、教程

---

## 许可证

MIT 许可证 — 详见 [LICENSE](LICENSE)。

---

## 致谢

- SM-2 算法由 [Piotr Woźniak](https://supermemo.guru/wiki/SuperMemo_1.0_for_DOS_(1987)#Algorithm_SM-2) 发明
- 灵感来自 [Anki](https://apps.ankiweb.net/) 间隔重复系统
- 为字节跳动 [Trae IDE](https://trae.ai/) 构建
