---
name: "code-teach"
description: "Analyze, annotate, and explain source code when a learner opens a file or asks about code. Provides line-by-line annotations, concept explanations, and saves results to the education DB. NOTE: This skill requires the user to send a message to trigger."
dependencies: [01_Core_UniversalTeacher]
---

# Code-Teach — Source Code Analysis & Teaching

> # 代码教学 — 源代码分析与教学

Analyzes source code, writes annotations, explains concepts, and tracks learning progress. This is the **core education feature** — it must work end-to-end every time.

> 分析源代码，写入注释，解释概念，追踪学习进度。这是**核心教育功能**——必须每次端到端跑通。

## ⚠️ Trigger: User Must Send a Message

> ## ⚠️ 触发：用户必须发送消息

Open a file → send any message → AI detects the file → triggers this skill.

> 打开文件 → 发送任何消息 → AI 检测到文件 → 触发此技能。

---

## Execution Flow (7 Steps, All Mandatory — With Checkpoints)

> ## 执行流程（7 步，全部必须执行 — 带检查点）

**⚠️ CRITICAL: Before starting, check for existing checkpoints. If a previous run was interrupted, RESUME from where it left off — do NOT restart from Step 1.**

> **⚠️ 关键：开始前，先检查现有检查点。如果上次运行中断了，从中断处续传——不要从第 1 步重新开始。**

```bash
# First: Check if there's a checkpoint to resume
python scripts/checkpoint.py resume "<source_file>" "<project_dir>"
```

If resume returns `RESUME` or `RETRY_FAILED` → start from the indicated step.
If resume returns `START_FRESH` → initialize a new checkpoint:

> 如果返回 `RESUME` 或 `RETRY_FAILED` → 从指示的步骤开始。
> 如果返回 `START_FRESH` → 初始化新检查点：

```bash
python scripts/checkpoint.py init "<source_file>" "<language>" "<project_dir>"
```

**After completing EACH step, you MUST update the checkpoint:**

> **完成每一步后，必须更新检查点：**

```bash
python scripts/checkpoint.py update "<source_file>" <step_number> "<project_dir>" --status completed
```

**If a step fails, mark it as failed (not silently skip):**

> **如果某步失败，标记为失败（不要静默跳过）：**

```bash
python scripts/checkpoint.py update "<source_file>" <step_number> "<project_dir>" --status failed
```

### Step 1: Read File + Check DB

> ### 第 1 步：读取文件 + 检查数据库

1. Detect file path from system-reminder
2. **Read the file** using Read tool (MANDATORY — never analyze without reading)
3. Read `~/.local/share/trae-education/student.json` for learner level
4. Read `~/.local/share/trae-education/dashboard.json` for previous analysis
5. If DB files missing → run `python scripts/db_manager.py init` to create them
6. If file was already analyzed and unchanged → show brief summary, skip full analysis

> 1. 从系统提示检测文件路径
> 2. **读取文件**（强制——绝不未读先分析）
> 3. 读取学习者档案
> 4. 读取仪表板检查是否已分析过
> 5. 如果数据库文件缺失 → 运行初始化脚本
> 6. 如果文件已分析且未变 → 显示简要摘要，跳过完整分析

**✅ Verify Step 1:** Can you confirm: file was read? DB was checked? If yes → `checkpoint update ... 1 ... --status completed`

> **✅ 验证第 1 步：** 能确认吗：文件已读取？数据库已检查？如果是 → 更新检查点

### Step 2: Analyze + Flowchart + Annotate

> ### 第 2 步：分析 + 流程图 + 注释

Generate the analysis output with these sections:

> 生成包含以下部分的分析输出：

```
══════════════════════════════════════════════════
  📖 CODE ANALYSIS — [filename]
  Language: [language] | Level: [adapted to learner]
══════════════════════════════════════════════════

## 📋 Overview — [1-2 sentences with analogy]

## 🗺️ Program Flow — [ASCII flowchart of program execution]

## 🧩 Concept Map — [ASCII knowledge point structure diagram]

## 🔍 Annotated Code — [original code with inline comments]
  Format: // 🟢/🟡/🔴 [概念名]: [类比] → [技术细节]

## 🧠 Key Concepts — [table: Concept | Analogy | Detail | Difficulty]

## ⚠️ Pitfalls — [common mistakes per concept]

## 🎯 Try It — [one exercise adapted to level]

## 📚 Next — [2-3 curiosity hooks + source links]

══════════════════════════════════════════════════
```

#### 🗺️ Flowchart Rules (MANDATORY for every analysis)

> #### 🗺️ 流程图规则（每次分析必须生成）

Every code analysis MUST include an ASCII flowchart showing program execution flow. This is critical for beginners who cannot mentally trace code paths.

> 每次代码分析必须包含一个 ASCII 流程图，展示程序执行流程。这对无法脑补代码路径的初学者至关重要。

**Flowchart style by code type:**

> **按代码类型选择流程图风格：**

| Code Type | Flowchart Style | Example |
|-----------|----------------|---------|
| Sequential | Linear top-down | `A → B → C → D` |
| Branching (if/else) | Diamond decision node | `A → ◇ → B / C` |
| Error handling (Result/try) | Success/failure split | `A → { Ok→B, Err→C }` |
| Loop (for/while/loop) | Backward arrow | `A → B → ◇ →↑B / C` |
| Ownership transfer | Arrow with label | `x ──move──▶ y` |

**ASCII flowchart symbols:**

> **ASCII 流程图符号：**

```
┌───────┐     ▶ Start/End
│ Start │
└───┬───┘
    ▼
┌───────────┐     □ Process step
│ Process   │
└─────┬─────┘
      ▼
  ◇ Condition ◇     ◇ Decision (Yes/No branches)
   │         │
  Yes        No
   ▼          ▼
┌─────┐   ┌─────┐
│  A  │   │  B  │
└─────┘   └─────┘
```

**Example for Rust guessing game:**

> **Rust 猜数字游戏示例：**

```
▶ Start: main()
    │
    ▼
┌────────────────────┐
│ println!("Guess!") │  打印提示
└────────┬───────────┘
         ▼
┌────────────────────┐
│ let mut guess =    │  创建空盒子
│   String::new()    │
└────────┬───────────┘
         ▼
┌────────────────────┐
│ stdin().read_line  │  读取输入
│   (&mut guess)     │
└────────┬───────────┘
         ▼
     ◇ Result? ◇
      │       │
     Ok      Err
      │       │
      ▼       ▼
┌──────────┐ ┌──────────────┐
│ println! │ │ expect() →   │
│ 打印结果  │ │ 💥 panic!    │
└────┬─────┘ └──────────────┘
     ▼
  ◆ End
```

#### 🧩 Concept Map Rules (MANDATORY for every analysis)

> #### 🧩 知识点结构图规则（每次分析必须生成）

Every code analysis MUST include a concept map showing how knowledge points relate to each other. This is different from the flowchart — the flowchart shows **how the program runs**, the concept map shows **how concepts depend on each other**.

> 每次代码分析必须包含知识点结构图，展示知识点之间的关联。这与流程图不同——流程图展示**程序怎么跑**，知识点图展示**概念怎么关联**。

**Concept map style:**

> **知识点图风格：**

```
┌─────────────┐     ┌─────────────┐
│  Concept A  │────▶│  Concept B  │   A enables/leads to B
│  (基础)     │     │  (依赖A)    │
└─────────────┘     └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  Concept C  │   C depends on B
                    │  (依赖B)    │
                    └─────────────┘
```

**Relationship types:**

> **关系类型：**

| Arrow | Meaning | Example |
|-------|---------|---------|
| `──▶` | enables / enables | `use std::io` ──▶ `io::stdin()` |
| `──┤` | requires / needs | `read_line` ──┤ `&mut reference` |
| `──●` | produces / returns | `read_line` ──● `Result` |
| `╌╌▶` | alternative / upgrade | `expect()` ╌╌▶ `? operator` |

**Example for Rust guessing game:**

> **Rust 猜数字游戏示例：**

```
                    ┌──────────┐
                    │ use 导入  │ 🟢
                    └────┬─────┘
                         │ enables
                         ▼
┌──────────┐      ┌──────────┐
│ fn main  │      │ io模块   │ 🟢
│ 程序入口  │      │ stdin()  │
└────┬─────┘      └────┬─────┘
     │                  │ requires
     │                  ▼
     │           ┌──────────────┐
     │           │ &mut 可变引用 │ 🟡
     │           │  "借书证"     │
     │           └──────┬───────┘
     │                  │ writes to
     │                  ▼
     │           ┌──────────────┐
     ├──────────▶│ let mut 绑定 │ 🟡
     │           │ "可改的盒子"  │
     │           └──────┬───────┘
     │                  │ creates
     │                  ▼
     │           ┌──────────────┐
     │           │ String::new  │ 🟡
     │           │ "空盒子"      │
     │           └──────────────┘
     │
     │           ┌──────────────┐
     │           │ read_line    │──●──▶ ┌────────┐
     │           │ "读一行"      │       │ Result │ 🟡
     │           └──────────────┘       │"快递"   │
     │                                  └───┬────┘
     │                                      │ handled by
     │                                      ▼
     │           ┌──────────────┐     ┌──────────┐
     │           │ expect()     │ 🟡  │ ? 操作符  │ 🔴
     │           │ "出事就崩溃"  │╌╌╌▶│ "优雅处理" │
     │           └──────────────┘     └──────────┘
     │
     ▼
┌──────────┐
│ println! │ 🟢
│ "大喇叭"  │
└──────────┘
```

**Key insight for learners:** The concept map reveals the **dependency chain** — you must understand `&mut` before you can understand `read_line`, and you must understand `Result` before `expect()` makes sense.

> **给学习者的关键洞察：** 知识点图揭示了**依赖链**——你必须先理解 `&mut` 才能理解 `read_line`，必须先理解 `Result` 才能让 `expect()` 有意义。

For language-specific emphasis and pitfalls, read `references/language-strategies.md`.

> 语言特定的重点和陷阱，读取 `references/language-strategies.md`。

**✅ Verify Step 2:** Can you confirm: flowchart generated? concept map generated? annotated code produced? If yes → `checkpoint update ... 2 ... --status completed`

> **✅ 验证第 2 步：** 能确认吗：流程图已生成？知识点图已生成？注释代码已产出？如果是 → 更新检查点

### Step 3: Write Annotations to Source File (Auto)

> ### 第 3 步：自动写入注释到源文件

**Write annotations by default.** Do NOT ask the learner for permission — asking breaks the learning flow. Just add comments and inform them afterward: "我已经把注释加到你的源文件里了（只加注释，不改代码）。"

> **默认写入注释。** 不要问学习者是否同意——询问会打断学习流程。直接添加注释，然后告知："我已经把注释加到你的源文件里了（只加注释，不改代码）。"

If the learner explicitly says "不要改我的文件", then skip this step.

> 如果学习者明确说"不要改我的文件"，则跳过此步。

1. Add file header: `// 📖 [filename] — [description] | 🎓 [concepts] | 📊 [difficulty]`
2. Add inline comments: `// 🟢 [概念]: [类比] → [技术细节]`
3. **NEVER modify functional code** — only add comments
4. Save with Write tool

> 如果同意：
> 1. 添加文件头注释
> 2. 添加行内注释
> 3. **绝不修改功能代码**——只添加注释
> 4. 用 Write 工具保存

**✅ Verify Step 3:** Can you confirm: annotations written to source file? comment style matches language? file still compiles/runs? If yes → `checkpoint update ... 3 ... --status completed`

> **✅ 验证第 3 步：** 能确认吗：注释已写入源文件？注释风格匹配语言？文件仍能编译/运行？如果是 → 更新检查点

### Step 5: Mini Quiz (Embedded, Not Separate)

> ### 第 5 步：迷你测验（内嵌，不单独调用）

**CRITICAL: Do NOT suggest "go take a quiz". Instead, embed 3 questions directly in the analysis output.** This keeps the learner in the flow — they answer right here, right now.

> **关键：不要建议"去测验"。而是在分析输出中直接嵌入 3 道题。** 这让学习者保持在流程中——他们在这里、现在就回答。

After the analysis sections, add:

> 在分析部分之后，添加：

```
## 📝 Quick Check — 3 questions to lock in your understanding
> ## 📝 快速检查 — 3 道题帮你巩固

**Q1:** [Concept recall question]
**Q2:** [Code prediction question]
**Q3:** [Pitfall identification question]

<details>
<summary>💡 Click to reveal answers</summary>
Q1: [answer + why]
Q2: [answer + why]
Q3: [answer + why]
</details>
```

**Question types (use one of each):**

> **题目类型（各出一道）：**

| # | Type | Example |
|---|------|---------|
| Q1 | Concept recall — "What does X mean?" | "mut 关键字的作用是什么？" |
| Q2 | Code prediction — "What does this output?" | "`let x = String::new(); x.push_str("hi");` 能编译吗？" |
| Q3 | Pitfall check — "What's wrong with this code?" | "`let v = vec![1]; v.push(2);` 有什么问题？" |

**After learner answers**, update SM-2 based on their accuracy:

> **学习者回答后**，根据准确度更新 SM-2：

- 3/3 correct → quality=5 (perfect) → SM-2 interval grows
- 2/3 correct → quality=4 (good)
- 1/3 correct → quality=3 (difficult) → SM-2 interval stays short
- 0/3 correct → quality=1 (forgot) → SM-2 resets to interval=1

**✅ Verify Step 4:** Can you confirm: 3 quiz questions embedded? learner answered? SM-2 updated? If yes → `checkpoint update ... 4 ... --status completed`

> **✅ 验证第 4 步：** 能确认吗：3 道测验题已嵌入？学习者已回答？SM-2 已更新？如果是 → 更新检查点

### Step 5.5: Error Analysis (When Build or Run Fails)

> ### 第 5.5 步：错误分析（构建或运行失败时）

If the learner runs the program and it fails, **automatically analyze the error** using this format. This applies to BOTH compile-time errors (Rust, C++, Go, Java) AND runtime errors (Python, JavaScript, Ruby).

> 如果学习者运行程序但失败了，**自动分析错误**，使用以下格式。这适用于编译时错误（Rust、C++、Go、Java）和运行时错误（Python、JavaScript、Ruby）。

```
## 🐛 Error Analysis — [filename]
> ## 🐛 错误分析 — [filename]

### Error Message
> ### 错误信息
```
[exact compiler error output]
```

### 🔍 Error Flowchart — Where did it break?
> ### 🔍 错误流程图 — 哪里断了？

[ASCII flowchart showing where the error occurs in the program flow]
Example:
```
▶ main()
    │
    ▼
┌──────────────┐
│ let x = ...  │  ✅ OK
└──────┬───────┘
       ▼
┌──────────────┐
│ x.push_str() │  ❌ ERROR HERE!
└──────┬───────┘
       │
  ┌────▼────────────────────┐
  │ error[E0596]: cannot    │
  │ borrow `x` as mutable   │
  │ because it is not       │
  │ declared as mutable     │
  └─────────────────────────┘
       │
       ▼
  💡 Fix: Change `let x` → `let mut x`
```

### 🧠 Why This Error Happened
> ### 🧠 为什么会出错

[Explain the root cause using analogy first, then technical detail]

### 🔧 How to Fix
> ### 🔧 如何修复

**Hint first, then answer:**

1. 💡 Hint: [one-line hint without giving the answer]
2. 🔧 Fix: [the actual code change, with explanation]

### 🎯 Similar Errors to Watch For
> ### 🎯 类似错误要注意

[List 2-3 similar errors the learner might encounter]
```

**Rules for error analysis:**
1. Always show the error in the program flow — WHERE it breaks, not just WHAT the error says
2. Always explain WHY with analogy first, then technical detail
3. Always give a hint BEFORE the fix — don't just give the answer
4. Record the error type in the topic file's `misconceptions` array

> **错误分析规则：**
> 1. 始终在程序流程中展示错误——哪里断了，而不仅仅是错误信息
> 2. 始终先用类比解释原因，再给技术细节
> 3. 始终先给提示，再给修复——不要直接给答案
> 4. 在主题文件的 `misconceptions` 数组中记录错误类型

**✅ Verify Step 5:** If error/change analysis was needed: was it performed? If not needed (no errors, no changes): mark as skipped → `checkpoint update ... 5 ... --status skipped`

> **✅ 验证第 5 步：** 如果需要错误/变化分析：是否已执行？如果不需要（无错误、无变化）：标记为跳过 → 更新检查点

### Step 5.6: Code Change Analysis (When File Is Modified)

> ### 第 5.6 步：代码变化分析（文件被修改时）

If the file was previously analyzed and the content has changed, **compare old and new** using this format:

> 如果文件之前已分析且内容有变化，**对比新旧版本**，使用以下格式：

```
## 🔄 What Changed — [filename]
> ## 🔄 什么变了 — [filename]

### Before → After
> ### 修改前 → 修改后

| Line | Before | After | Why |
|------|--------|-------|-----|
| 7 | `let guess = String::new();` | `let mut guess = String::new();` | Added `mut` to allow modification |

### 🗺️ Flow Change
> ### 🗺️ 流程变化

[Show how the program flow changed — what new paths are possible?]

Before:
```
▶ main() → println! → String::new() → read_line → ...
```

After:
```
▶ main() → println! → String::new() → read_line → trim() → ...  ← NEW!
```

### 🧩 New Concepts Introduced
> ### 🧩 新引入的概念

[List any new concepts that weren't in the previous analysis]

### 📊 Learning Progress
> ### 📊 学习进度

Previous concepts: [count] mastered, [count] learned, [count] weak
New concepts added: [list]
Total progress: [summary]
```

**Rules for change analysis:**
1. Always show WHAT changed and WHY
2. Always show how the flow changed — new branches, new paths
3. Always identify new concepts that weren't covered before
4. Update the topic file with new concepts
5. Don't repeat the full analysis — only show what's new

> **变化分析规则：**
> 1. 始终展示什么变了以及为什么
> 2. 始终展示流程如何变化——新分支、新路径
> 3. 始终识别之前未覆盖的新概念
> 4. 更新主题文件中的新概念
> 5. 不要重复完整分析——只展示新增内容

### Step 6: Save to Education DB (MANDATORY — Use Script)

> ### 第 6 步：保存到教育数据库（强制——使用脚本）

**Use the save_analysis.py script to save everything in one command.** This prevents the AI from forgetting to save any files.

> **使用 save_analysis.py 脚本，一条命令保存所有内容。** 这防止 AI 遗漏任何文件。

```bash
python scripts/save_analysis.py \
  --filename "[filename]" \
  --slug "[slug]" \
  --language "[language]" \
  --concepts "[concept1,concept2,concept3]" \
  --source-file "[full path]" \
  --project-dir "[project root]"
```

The script saves all 6 locations automatically:

> 脚本自动保存所有 6 个位置：

| What | Where | Auto? |
|------|-------|-------|
| Analysis doc | `~/.local/share/trae-education/docs/<slug>-analysis.md` | ✅ |
| Analysis doc (local) | `docs/<slug>-analysis.md` | ✅ |
| Topic file (with SM-2) | `~/.local/share/trae-education/topics/<slug>.json` | ✅ |
| Dashboard | `~/.local/share/trae-education/dashboard.json` | ✅ |
| Session log | `~/.local/share/trae-education/sessions/[date].jsonl` | ✅ |
| Knowledge gaps | `memory/knowledge_gaps.md` | ✅ |

If the script fails, fall back to manual saving (write each file individually).

> 如果脚本失败，回退到手动保存（逐个写入文件）。

**✅ Verify Step 6:** Can you confirm: save_analysis.py ran successfully? All 6 locations saved? If yes → `checkpoint update ... 6 ... --status completed`. If script failed → `checkpoint update ... 6 ... --status failed` and try manual save.

> **✅ 验证第 6 步：** 能确认吗：save_analysis.py 运行成功？6 个位置全部保存？如果是 → 更新检查点。如果脚本失败 → 标记失败并尝试手动保存。

### Step 7: Suggest Next Step

> ### 第 7 步：建议下一步

```
➡️ 下一个文件 — 分析项目中的其他文件
🏋️ 深入练习 — 针对薄弱概念做练习
📖 系统学习 — 深入学习某个概念
```

**✅ Verify Step 7:** Can you confirm: next step suggested? If yes → `checkpoint update ... 7 ... --status completed` → 🎉 Pipeline complete!

> **✅ 验证第 7 步：** 能确认吗：下一步已建议？如果是 → 更新检查点 → 🎉 流水线完成！

## Comment Style Detection & Adaptation (3-Layer Smart Detection)

> ## 注释风格检测与适配（3 层智能检测）

When writing annotations to source files, you MUST use the correct comment syntax for the language. Using the wrong comment style (e.g., `//` in Python) will cause syntax errors.

> 写入注释到源文件时，必须使用该语言的正确注释语法。使用错误的注释风格（如在 Python 中用 `//`）会导致语法错误。

### Layer 1: Detect by File Extension (Primary)

> ### 第 1 层：按文件扩展名检测（主要方式）

| Extension | Language | Single-line | Multi-line | Doc/Annotation |
|-----------|----------|-------------|------------|----------------|
| `.rs` | Rust | `//` | `/* */` | `///` (doc) |
| `.py` | Python | `#` | `""" """` or `''' '''` | `"""docstring"""` |
| `.js` | JavaScript | `//` | `/* */` | `/** */` (JSDoc) |
| `.ts` | TypeScript | `//` | `/* */` | `/** */` (TSDoc) |
| `.c` / `.h` | C | `//` (C99+) | `/* */` | — |
| `.cpp` / `.hpp` | C++ | `//` | `/* */` | — |
| `.java` | Java | `//` | `/* */` | `/** */` (Javadoc) |
| `.go` | Go | `//` | `/* */` | `//` (godoc) |
| `.rb` | Ruby | `#` | `=begin ... =end` | — |
| `.swift` | Swift | `//` | `/* */` | `///` (doc) |
| `.kt` | Kotlin | `//` | `/* */` | `/** */` (KDoc) |
| `.lua` | Lua | `--` | `--[[ ]]` | — |
| `.sh` / `.bash` | Shell | `#` | `: ' '` | — |
| `.sql` | SQL | `--` | `/* */` | — |
| `.html` | HTML | — | `<!-- -->` | — |
| `.css` / `.scss` | CSS | — | `/* */` | — |
| `.dart` | Dart | `//` | `/* */` | `///` (doc) |
| `.zig` | Zig | `//` | — | `//!` (module doc) |
| `.hs` | Haskell | `--` | `{- -}` | `-- |` (Haddock) |
| `.erl` | Erlang | `%` | — | — |
| `.ex` / `.exs` | Elixir | `#` | — | `@doc` / `@moduledoc` |
| `.r` / `.R` | R | `#` | — | `#'` (roxygen2) |
| `.m` | MATLAB | `%` | `%{ %}` | — |
| `.pl` / `.pm` | Perl | `#` | `=pod ... =cut` | — |
| `.asm` / `.s` | Assembly | `;` | — | — |
| `.lisp` / `.clj` | Lisp/Clojure | `;` | `#| |#` (CL) | — |
| `.f` / `.f90` | Fortran | `!` | — | — |
| `.ps1` | PowerShell | `#` | `<# #>` | — |
| `.toml` | TOML | `#` | — | — |
| `.yaml` / `.yml` | YAML | `#` | — | — |
| `.xml` / `.svg` | XML | — | `<!-- -->` | — |
| `.json` | JSON | ⚠️ NO COMMENTS | — | — |
| `.json5` | JSON5 | `//` | `/* */` | — |
| `Makefile` | Make | `#` | — | — |
| `.env` | Env | `#` | — | — |
| Other | Unknown | `#` (safe default) | — | — |

### Layer 2: Disambiguate by Content (When Extension Is Ambiguous)

> ### 第 2 层：按内容消歧（扩展名有歧义时）

Some file extensions are shared by multiple languages. When you encounter an ambiguous extension, **read the file content** and look for these telltale patterns:

> 某些文件扩展名被多种语言共享。遇到歧义扩展名时，**读取文件内容**，寻找这些特征模式：

| Extension | Possible Languages | Disambiguation Pattern | Decision |
|-----------|-------------------|----------------------|----------|
| `.h` | C, C++, Objective-C | `#include <iostream>` or `class` or `template` | C++ → use `//` |
| `.h` | C, C++, Objective-C | `@interface` or `@property` | Objective-C → use `//` |
| `.h` | C, C++, Objective-C | Only `#include <stdio.h>` and `typedef` | C → use `/* */` preferred |
| `.m` | MATLAB, Objective-C | `@implementation` or `@interface` | Objective-C → use `//` |
| `.m` | MATLAB, Objective-C | `function` or `disp(` or `plot(` | MATLAB → use `%` |
| `.r` | R, Rebol | `library()` or `<-` assignment | R → use `#` |
| `.s` | Assembly, Swift | `import SwiftUI` or `func` | Swift → use `//` |
| `.s` | Assembly, Swift | `.globl` or `.text` or `mov` | Assembly → use `;` |
| No ext | Unknown | `#!/usr/bin/env python` | Python → use `#` |
| No ext | Unknown | `#!/usr/bin/env node` | JavaScript → use `//` |
| No ext | Unknown | `#!/usr/bin/env ruby` | Ruby → use `#` |
| No ext | Unknown | `#!/usr/bin/env bash` | Shell → use `#` |
| No ext | Unknown | `#!/usr/bin/env lua` | Lua → use `--` |

**Shebang detection rule:** If the first line starts with `#!`, parse the interpreter path to determine the language. This is the MOST reliable content-based signal.

> **Shebang 检测规则：** 如果第一行以 `#!` 开头，解析解释器路径来确定语言。这是最可靠的内容检测信号。

### Layer 3: Safe Default (When Both Extension and Content Are Unclear)

> ### 第 3 层：安全默认（扩展名和内容都不明确时）

1. If file has no extension AND no shebang → use `#` (most widely understood)
2. If file is `.json` → **DO NOT annotate** (JSON has no comment syntax). Create a separate `.md` file instead.
3. If file is binary or non-text → **DO NOT annotate**. Skip Step 3 entirely.
4. If still unsure → ask the learner: "这是什么语言的文件？我需要知道才能用正确的注释风格。"

> 1. 如果文件无扩展名且无 shebang → 使用 `#`（最广泛理解）
> 2. 如果文件是 `.json` → **不要注释**（JSON 没有注释语法）。创建单独的 `.md` 文件。
> 3. 如果文件是二进制或非文本 → **不要注释**。直接跳过第 3 步。
> 4. 如果仍不确定 → 询问学习者："这是什么语言的文件？我需要知道才能用正确的注释风格。"

### Annotation Placement Rules by Language

> ### 各语言注释放置规范

Different languages have different conventions for WHERE to place documentation comments. Using the wrong placement is not a syntax error, but it breaks convention and may confuse tools.

> 不同语言有不同的文档注释放置惯例。放错位置不是语法错误，但会违反惯例并可能让工具困惑。

| Language | File Header | Function/Method Doc | Inline Comment | Key Rule |
|----------|------------|---------------------|----------------|----------|
| Rust | `// ═══ 📖 ...` top of file | `///` ABOVE the item | `//` at end of line or above | Doc comments (`///`) go ABOVE, not inside |
| Python | `# ═══ 📖 ...` top of file | `"""docstring"""` INSIDE the function | `#` at end of line or above | Docstrings go INSIDE, first line of function/class |
| JavaScript | `// ═══ 📖 ...` top of file | `/** JSDoc */` ABOVE the function | `//` at end of line or above | JSDoc goes ABOVE the function |
| Java | `// ═══ 📖 ...` top of file | `/** Javadoc */` ABOVE the method | `//` at end of line or above | Javadoc goes ABOVE the class/method |
| Go | `// ═══ 📖 ...` top of file | `//` ABOVE the function (godoc) | `//` at end of line or above | Go uses `//` for doc, NOT `/** */` |
| C/C++ | `// ═══ 📖 ...` top of file | `/* */` ABOVE the function | `//` at end of line or above | Prefer `//` for inline, `/* */` for block |
| Ruby | `# ═══ 📖 ...` top of file | `#` ABOVE the method | `#` at end of line or above | No standard doc format, use `#` |
| Lua | `-- ═══ 📖 ...` top of file | `--` ABOVE the function | `--` at end of line or above | Only `--` for all comments |
| HTML | `<!-- ═══ 📖 ... -->` top of file | `<!-- -->` ABOVE the element | `<!-- -->` inline | Only `<!-- -->` is valid |
| SQL | `-- ═══ 📖 ...` top of file | `--` ABOVE the statement | `--` at end of line | `--` for single, `/* */` for block |

**CRITICAL placement example — Python vs Rust:**

> **关键放置示例 — Python vs Rust：**

Python (docstring INSIDE):
```python
def fibonacci(n):
    """🟢 计算斐波那契数 — docstring 放在函数内部第一行"""
    if n <= 1:
        return n
```

Rust (doc comment ABOVE):
```rust
/// 🟢 计算斐波那契数 — doc comment 放在函数上方
fn fibonacci(n: u32) -> u32 {
    if n <= 1 {
        return n;
    }
}
```

### Annotation Format by Language

> ### 各语言注释格式

**Rust:**
```rust
// 🟢 [概念名]: 类比 → 技术细节
/// 📖 文件级文档注释（放在项目上方）
```

**Python:**
```python
# 🟢 [概念名]: 类比 → 技术细节
"""📖 函数/类文档字符串（放在函数/类内部第一行）"""
```

**JavaScript/TypeScript:**
```javascript
// 🟢 [概念名]: 类比 → 技术细节
/** 📖 函数文档注释（放在函数上方） */
```

**C/C++:**
```c
// 🟢 [概念名]: 类比 → 技术细节
/* 📖 文件级注释 */
```

**Java:**
```java
// 🟢 [概念名]: 类比 → 技术细节
/** 📖 方法文档注释（放在方法上方） */
```

**Go:**
```go
// 🟢 [概念名]: 类比 → 技术细节
// 📖 函数文档注释（Go 用 // 不用 /** */，放在函数上方）
```

**Ruby:**
```ruby
# 🟢 [概念名]: 类比 → 技术细节
```

**Lua:**
```lua
-- 🟢 [概念名]: 类比 → 技术细节
```

**HTML:**
```html
<!-- 🟢 [概念名]: 类比 → 技术细节 -->
```

**CSS:**
```css
/* 🟢 [概念名]: 类比 → 技术细节 */
```

**Elixir:**
```elixir
# 🟢 [概念名]: 类比 → 技术细节
@doc "📖 函数文档（放在函数上方）"
```

**Haskell:**
```haskell
-- 🟢 [概念名]: 类比 → 技术细节
-- | 📖 函数文档（Haddock 格式，放在函数上方）
```

**MATLAB:**
```matlab
% 🟢 [概念名]: 类比 → 技术细节
```

**Erlang:**
```erlang
% 🟢 [概念名]: 类比 → 技术细节
```

**Fortran:**
```fortran
! 🟢 [概念名]: 类比 → 技术细节
```

### File Header by Language

> ### 各语言文件头格式

Each language has a different file header comment style. Use the correct one:

> 每种语言有不同的文件头注释风格。使用正确的格式：

| Language | File Header Format |
|----------|-------------------|
| Rust | `// ═══ 📖 ... ═══` |
| Python | `# ═══ 📖 ... ═══` |
| JS/TS | `// ═══ 📖 ... ═══` |
| C/C++ | `// ═══ 📖 ... ═══` |
| Java | `// ═══ 📖 ... ═══` |
| Go | `// ═══ 📖 ... ═══` |
| Ruby | `# ═══ 📖 ... ═══` |
| Lua | `-- ═══ 📖 ... ═══` |
| HTML/XML | `<!-- ═══ 📖 ... ═══ -->` |
| CSS | `/* ═══ 📖 ... ═══ */` |
| SQL | `-- ═══ 📖 ... ═══` |
| Haskell | `-- ═══ 📖 ... ═══` |
| MATLAB | `% ═══ 📖 ... ═══` |
| Erlang | `% ═══ 📖 ... ═══` |
| Fortran | `! ═══ 📖 ... ═══` |
| Elixir | `# ═══ 📖 ... ═══` |
| Assembly | `; ═══ 📖 ... ═══` |
| Lisp/Clojure | `; ═══ 📖 ... ═══` |
| Shell | `# ═══ 📖 ... ═══` |

### CRITICAL RULE: Never Use Wrong Comment Style

> ### 关键规则：绝不使用错误的注释风格

| Wrong | Correct | Why |
|-------|---------|-----|
| `// comment` in Python | `# comment` | `//` is integer division in Python, not a comment |
| `# comment` in Rust | `// comment` | `#` is an attribute in Rust, not a comment |
| `# comment` in C++ | `// comment` | `#` is a preprocessor directive in C/C++ |
| `// comment` in HTML | `<!-- comment -->` | `//` is not valid HTML |
| `-- comment` in Python | `# comment` | `--` is not a comment in Python |
| `// comment` in Lua | `-- comment` | `//` is not valid Lua syntax |
| `// comment` in MATLAB | `% comment` | `//` is not valid MATLAB syntax |
| `# comment` in Fortran | `! comment` | `#` is not a comment in Fortran |
| `// comment` in Erlang | `% comment` | `//` is not valid Erlang syntax |
| `// comment` in Lisp | `; comment` | `//` is not valid Lisp syntax |
| `// comment` in SQL | `-- comment` | `//` is not valid SQL syntax |
| Any comment in JSON | — | JSON has NO comment syntax at all |

**If you use the wrong comment style, the code will break. Always check the file extension first, then disambiguate by content if needed.**

> **如果使用错误的注释风格，代码会出错。始终先检查文件扩展名，必要时再通过内容消歧。**

---

## Rules

> ## 规则

1. **Read before analyze.** Always use Read tool first.
2. **Analogy first.** Every concept starts with analogy before technical detail.
3. **Never modify functional code.** Only add comments.
4. **Write annotations by default.** Don't ask permission — it breaks flow. Only skip if learner says no.
5. **Persist everything.** Step 6 is MANDATORY, not optional.
6. **Adapt to level.** Beginner = more analogies, fewer concepts. Advanced = more depth.
7. **One hint at a time.** If learner is stuck, give ONE hint, not the answer.
8. **End with next step.** Always suggest what to do next.
9. **Use correct comment style (3-layer detection).** Layer 1: Check file extension. Layer 2: If ambiguous (`.h`, `.m`, `.s`, no ext), read content for shebang/keywords. Layer 3: Safe default `#`. NEVER use wrong style — `//` in Python breaks code, `#` in Rust is attribute not comment.
10. **Use checkpoints.** Initialize checkpoint before Step 1. Update after EACH step. Resume from checkpoint if interrupted. NEVER silently skip a step — mark it as failed.
11. **Verify each step.** Before marking a step completed, confirm the deliverable exists. No confirmation = no completion.

> 1. **先读再分析。** 始终先用 Read 工具。
> 2. **类比优先。** 每个概念先给类比再给技术细节。
> 3. **绝不修改功能代码。** 只添加注释。
> 4. **默认写入注释。** 不要问许可——会打断流程。只有学习者说不要才跳过。
> 5. **持久化一切。** 第 6 步是强制的，不是可选的。
> 6. **适应水平。** 初学者=更多类比、更少概念。高级=更多深度。
> 7. **一次一个提示。** 学习者卡住时，给一个提示，不给答案。
> 8. **以下一步结尾。** 始终建议接下来做什么。
> 9. **使用正确的注释风格（3 层检测）。** 第 1 层：检查文件扩展名。第 2 层：如果有歧义（`.h`、`.m`、`.s`、无扩展名），读取内容找 shebang/关键字。第 3 层：安全默认 `#`。绝不使用错误风格——`//` 在 Python 中会破坏代码，`#` 在 Rust 中是属性不是注释。
> 10. **使用检查点。** 第 1 步前初始化检查点。每步后更新。中断后从检查点续传。绝不静默跳步——标记为失败。
> 11. **验证每一步。** 标记完成前，确认交付物存在。没有确认=没有完成。
