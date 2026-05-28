# Language-Specific Analysis Strategies
> # 语言特定分析策略

This file provides detailed analysis strategies for each supported programming language.
> 本文件提供每种支持编程语言的详细分析策略。

## Rust (.rs)

### Key Concepts to Emphasize
- Ownership, borrowing, lifetimes
- Pattern matching (match, if let)
- Error handling (Result, Option, ?)
- Traits and generics
- Move semantics vs Copy types

### Common Pitfalls
- Forgetting `mut` keyword
- Borrow checker violations (multiple mutable borrows)
- Lifetime annotations confusion
- String vs &str confusion
- Integer overflow in debug vs release

### Analogy Templates
- Ownership → "每个值都有一个主人，主人离开值就消失"
- Borrowing → "借书证：借了要还，不能同时借给两个人改"
- Lifetime → "身份证有效期：引用不能活得比数据久"

## Python (.py)

### Key Concepts to Emphasize
- Dynamic typing and duck typing
- List/dict comprehensions
- Decorators and context managers
- Generators and iterators
- Async/await patterns

### Common Pitfalls
- Mutable default arguments (`def f(x=[])`)
- Late binding closures in loops
- `is` vs `==` comparison
- GIL limitations for CPU-bound tasks
- Module circular imports

### Analogy Templates
- Decorator → "给函数穿衣服：不改变函数本身，但加了新功能"
- Generator → "流水线：一次生产一个，不用一次全做好"
- Context manager → "借东西用完自动还：with 语句"

## JavaScript/TypeScript (.js/.ts)

### Key Concepts to Emphasize
- Closures and scope chain
- Prototype chain and inheritance
- Event loop and microtasks/macrotasks
- Promise and async/await
- Type system (TypeScript)

### Common Pitfalls
- `this` binding in callbacks
- Promise vs callback hell
- Type assertions vs type guards (TS)
- Hoisting confusion
- `var` vs `let` vs `const` scoping

### Analogy Templates
- Closure → "背包：函数出门时带上自己创建时的环境"
- Event loop → "餐厅叫号：单线程排队处理"
- Prototype → "家谱：自己没有就找爸爸要"

## C/C++ (.c/.cpp/.h)

### Key Concepts to Emphasize
- Memory management (malloc/free, new/delete)
- Pointers and references
- RAII pattern (C++)
- Templates (C++)
- Undefined behavior

### Common Pitfalls
- Buffer overflows
- Dangling pointers
- Memory leaks
- Double free
- Off-by-one errors

### Analogy Templates
- Pointer → "门牌号：存的是地址，不是房子本身"
- RAII → "自动门：人走了门自动关，资源自动释放"
- Template → "模具：一个模板铸造多种类型"

## Java (.java)

### Key Concepts to Emphasize
- OOP principles (encapsulation, inheritance, polymorphism)
- Generics and type erasure
- Streams and lambdas
- Concurrency (threads, locks, CompletableFuture)
- JVM internals

### Common Pitfalls
- NullPointerException
- Type erasure surprises
- Thread safety issues
- Memory leaks via static references
- Equals/hashCode contract

### Analogy Templates
- Interface → "合同：规定要做什么，不管怎么做"
- Generic → "万能容器：贴个标签说里面装什么"
- Thread → "厨师：多个厨师同时做菜，但要协调用灶台"

## Go (.go)

### Key Concepts to Emphasize
- Goroutines and channels
- Interface satisfaction (structural typing)
- Error handling patterns
- Slice vs array
- Defer, panic, recover

### Common Pitfalls
- Goroutine leaks
- Nil interface values vs nil underlying type
- Loop variable capture in goroutines
- Channel deadlock
- Shadowed variables

### Analogy Templates
- Goroutine → "轻量级工人：比线程便宜，可以雇很多"
- Channel → "管道：工人之间传递材料的通道"
- Interface → "能力证书：只要有这个能力就行，不管你是谁"

## Unknown/Other Languages

### Generic Analysis Strategy
1. Control flow (if/else, loops, switch)
2. Data structures (arrays, maps, objects)
3. I/O operations (read, write, print)
4. Error handling patterns
5. Module/import system
6. Function definitions and calls

### Comment Style Detection (Complete Reference — 3-Layer Smart Detection)

> ### 注释风格检测（完整参考 — 3 层智能检测）

**Rule: Always detect from file extension FIRST. If ambiguous, use content-based disambiguation. If still unclear, use safe default.**

> **规则：始终先从文件扩展名检测。如果有歧义，用内容消歧。如果仍不确定，使用安全默认值。**

#### Layer 1: Extension-Based Detection (Primary)

> #### 第 1 层：扩展名检测（主要方式）

##### Tier 1: `//` Single-line (C-family)
Languages: Rust, C, C++, Java, Go, JavaScript, TypeScript, Swift, Kotlin, Dart, Zig, Odin
- Safe for: `.rs`, `.c`, `.cpp`, `.h`, `.hpp`, `.java`, `.go`, `.js`, `.ts`, `.swift`, `.kt`, `.dart`, `.zig`
- Multi-line: `/* ... */`
- Doc variant: `///` (Rust, Swift, Dart), `/** */` (Java, JS, TS, Kotlin), `//!` (Zig module doc)

##### Tier 2: `#` Single-line (Scripting)
Languages: Python, Ruby, Shell, Perl, R, YAML, TOML, Makefile, Elixir, PowerShell
- Safe for: `.py`, `.rb`, `.sh`, `.bash`, `.pl`, `.pm`, `.r`, `.R`, `.yaml`, `.yml`, `.toml`, `Makefile`, `.ex`, `.exs`, `.ps1`, `.env`
- Multi-line: Python uses `""" """`, Ruby uses `=begin...=end`, Perl uses `=pod...=cut`
- Doc variant: Python `"""docstring"""`, Elixir `@doc` / `@moduledoc`, R `#'` (roxygen2)

##### Tier 3: `--` Single-line (SQL-family)
Languages: SQL, Haskell, Lua, Ada, VHDL
- Safe for: `.sql`, `.hs`, `.lua`, `.adb`, `.vhd`
- Multi-line: SQL/C `/* */`, Lua `--[[ ]]`, Haskell `{- -}`
- Doc variant: Haskell `-- |` (Haddock)

##### Tier 4: Special Formats
| Language | Extension | Comment Syntax |
|----------|-----------|---------------|
| HTML | `.html`, `.htm` | `<!-- comment -->` |
| CSS | `.css`, `.scss`, `.less` | `/* comment */` |
| XML | `.xml`, `.svg`, `.xhtml` | `<!-- comment -->` |
| Markdown | `.md` | `<!-- comment -->` (HTML) or no annotation |
| JSON | `.json` | ⚠️ NO COMMENTS — do not annotate JSON files |
| JSON5 | `.json5` | `//` or `/* */` |
| TOML | `.toml` | `# comment` |
| YAML | `.yaml`, `.yml` | `# comment` |
| Assembly | `.asm`, `.s` | `; comment` |
| Lisp | `.lisp`, `.clj` | `; comment` |
| Erlang | `.erl` | `% comment` |
| MATLAB | `.m` | `% comment` |
| Fortran | `.f`, `.f90` | `! comment` |
| PowerShell | `.ps1` | `# comment` |

#### Layer 2: Content-Based Disambiguation

> #### 第 2 层：基于内容的消歧

When the file extension is ambiguous, read the file content and look for these patterns:

> 当文件扩展名有歧义时，读取文件内容，寻找以下模式：

**Shebang detection (most reliable):**
| First Line | Language | Comment Style |
|-----------|----------|---------------|
| `#!/usr/bin/env python` | Python | `#` |
| `#!/usr/bin/env python3` | Python | `#` |
| `#!/usr/bin/env node` | JavaScript | `//` |
| `#!/usr/bin/env ruby` | Ruby | `#` |
| `#!/usr/bin/env bash` / `#!/bin/bash` | Shell | `#` |
| `#!/usr/bin/env lua` | Lua | `--` |
| `#!/usr/bin/env perl` | Perl | `#` |
| `#!/usr/bin/env Rscript` | R | `#` |
| `#!/usr/bin/env elixir` | Elixir | `#` |

**Ambiguous extension disambiguation:**
| Extension | Pattern → Language | Comment Style |
|-----------|-------------------|---------------|
| `.h` | `class` / `template` / `namespace` → C++ | `//` |
| `.h` | `@interface` / `@implementation` → Objective-C | `//` |
| `.h` | Only `#include <stdio.h>` + `typedef` → C | `/* */` preferred |
| `.m` | `@implementation` / `@interface` → Objective-C | `//` |
| `.m` | `function` / `disp(` / `plot(` → MATLAB | `%` |
| `.r` | `library()` / `<-` assignment → R | `#` |
| `.s` | `import SwiftUI` / `func` → Swift | `//` |
| `.s` | `.globl` / `.text` / `mov` → Assembly | `;` |
| `.clj` | `ns` / `defn` / `def` → Clojure | `;` |
| `.lisp` | `defun` / `defvar` → Common Lisp | `;` |

#### Layer 3: Safe Default

> #### 第 3 层：安全默认

If the language cannot be determined:
- Use `#` as the default single-line comment (most widely understood)
- Do NOT write annotations to `.json` files (no comment syntax)
- Do NOT write annotations to binary files
- Ask the learner: "What language is this file?"

> 如果无法确定语言：
> - 使用 `#` 作为默认单行注释（最广泛理解）
> - 不要向 `.json` 文件写入注释（无注释语法）
> - 不要向二进制文件写入注释
> - 询问学习者："这是什么语言的文件？"

#### Annotation Placement Rules (Language-Specific)

> #### 注释放置规范（语言特定）

**CRITICAL: Different languages have different conventions for WHERE to place documentation.**

> **关键：不同语言有不同的文档注释放置惯例。**

| Language | Doc Placement | Example |
|----------|--------------|---------|
| Rust | `///` ABOVE the item | `/// Doc\nfn foo() {}` |
| Python | `"""docstring"""` INSIDE first line | `def foo():\n    """Doc"""\n    pass` |
| JavaScript | `/** JSDoc */` ABOVE the function | `/** Doc */\nfunction foo() {}` |
| Java | `/** Javadoc */` ABOVE the method | `/** Doc */\nvoid foo() {}` |
| Go | `//` ABOVE the function | `// Doc\nfunc foo() {}` |
| C/C++ | `/* */` ABOVE the function | `/* Doc */\nvoid foo() {}` |
| Haskell | `-- |` ABOVE the function | `-- | Doc\nfoo :: Int` |
| Elixir | `@doc` ABOVE the function | `@doc "Doc"\ndef foo do end` |

**Common mistake: Putting Python docstrings ABOVE the function (wrong) vs INSIDE (correct):**

> **常见错误：把 Python docstring 放在函数上方（错误）vs 内部（正确）：**

```python
# ❌ WRONG — This is NOT a docstring, it's just a comment above the function
# 计算斐波那契数
def fibonacci(n):
    return n

# ✅ CORRECT — Docstring goes INSIDE the function, first line
def fibonacci(n):
    """计算斐波那契数 — docstring 放在函数内部第一行"""
    return n
```

```rust
// ✅ CORRECT in Rust — Doc comment goes ABOVE the item
/// 计算斐波那契数 — doc comment 放在函数上方
fn fibonacci(n: u32) -> u32 {
    n
}
```

## Language-Specific Annotation Examples

> ## 各语言注释示例

### Rust (.rs)
```rust
// ═══════════════════════════════════════════════════════════════
// 📖 main.rs — 猜数字游戏用户输入部分
// 🎓 关键概念: use, fn main, println!, let mut, String, &mut, Result, expect
// 📊 难度: 初学者
// ═══════════════════════════════════════════════════════════════

use std::io;

fn main() {
    // 🟢 [println! 宏]: 大喇叭广播 → ! 表示宏，不是函数
    println!("Guess the number!");
}
```

### Python (.py)
```python
# ═══════════════════════════════════════════════════════════════
# 📖 fibonacci.py — 斐波那契数列
# 🎓 关键概念: def, if/else, return, 递归, for, range, f-string
# 📊 难度: 初学者
# ═══════════════════════════════════════════════════════════════

def fibonacci(n):
    # 🟢 [if 条件分支]: 十字路口 → 最简单的情况直接返回
    if n <= 1:
        return n
    # 🟡 [递归]: 俄罗斯套娃 → 自己调用自己
    return fibonacci(n - 1) + fibonacci(n - 2)
```

### JavaScript (.js)
```javascript
// ═══════════════════════════════════════════════════════════════
// 📖 user_api.js — 用户API请求
// 🎓 关键概念: fetch, Promise, .then/.catch, async/await, try/catch
// 📊 难度: 中级
// ═══════════════════════════════════════════════════════════════

function fetchUser(id) {
  // 🟢 [fetch API]: 快递员发请求 → 发送HTTP请求获取数据
  return fetch(`/api/users/${id}`)
    // 🟡 [.then]: 排队取件 → Promise链式调用
    .then(response => {
      // 🟡 [response.ok]: 检查包裹是否完好 → HTTP状态码200-299
      if (!response.ok) {
        throw new Error('User not found');
      }
      return response.json();
    });
}
```

### C++ (.cpp)
```cpp
// ═══════════════════════════════════════════════════════════════
// 📖 pointer_walk.cpp — 指针遍历数组
// 🎓 关键概念: #include, vector, 指针, 解引用, 指针算术
// 📊 难度: 中级
// ═══════════════════════════════════════════════════════════════

#include <iostream>
#include <vector>
using namespace std;

int main() {
    // 🟢 [vector]: 可变长度数组 → 比C数组更安全
    vector<int> nums = {1, 2, 3, 4, 5};
    // 🟡 [指针]: 门牌号 → 存的是地址，不是房子本身
    int* ptr = &nums[0];
}
```

### Go (.go)
```go
// ═══════════════════════════════════════════════════════════════
// 📖 worker_pool.go — 工人池并发模式
// 🎓 关键概念: goroutine, channel, WaitGroup, defer, range channel
// 📊 难度: 中级
// ═══════════════════════════════════════════════════════════════

package main

// 🟢 [chan channel]: 传送带 → goroutine之间传递数据的管道
func worker(id int, jobs <-chan int, results chan<- int, wg *sync.WaitGroup) {
    // 🟡 [defer]: 最后一定做 → 函数结束时自动执行
    defer wg.Done()
}
```

### HTML (.html)
```html
<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- 📖 index.html — 主页面 -->
<!-- 🎓 关键概念: semantic HTML, form, accessibility -->
<!-- 📊 难度: 初学者 -->
<!-- ═══════════════════════════════════════════════════════════════ -->

<!-- 🟢 [header]: 页面头部 → 语义化标签，不是<div> -->
<header>
  <!-- 🟢 [nav]: 导航区域 → 包含页面主要导航链接 -->
  <nav></nav>
</header>
```

### Elixir (.ex)
```elixir
# ═══════════════════════════════════════════════════════════════
# 📖 server.ex — GenServer 进程
# 🎓 关键概念: use GenServer, handle_call, handle_cast, start_link
# 📊 难度: 中级
# ═══════════════════════════════════════════════════════════════

defmodule MyServer do
  # 🟢 [use GenServer]: 继承行为 → 自动获得默认回调实现
  use GenServer

  # 🟡 [handle_call]: 同步请求 → 调用者等待回复
  def handle_call(:get, _from, state) do
    {:reply, state, state}
  end
end
```

### Haskell (.hs)
```haskell
-- ═══════════════════════════════════════════════════════════════
-- 📖 QuickSort.hs — 快速排序
-- 🎓 关键概念: pattern matching, list comprehension, recursion, type signature
-- 📊 难度: 中级
-- ═══════════════════════════════════════════════════════════════

-- 🟢 [type signature]: 契约声明 → 声明函数的输入输出类型
quicksort :: Ord a => [a] -> [a]
-- 🟡 [pattern matching]: 按形状匹配 → 空列表直接返回
quicksort [] = []
-- 🟡 [list comprehension]: 过滤器 → 选出比基准小/大的元素
quicksort (x:xs) = quicksort [y | y <- xs, y < x]
                    ++ [x] ++
                    quicksort [y | y <- xs, y >= x]
```

### MATLAB (.m)
```matlab
% ═══════════════════════════════════════════════════════════════
% 📖 plot_sine.m — 正弦波绘图
% 🎓 关键概念: linspace, sin, plot, xlabel/ylabel, title
% 📊 难度: 初学者
% ═══════════════════════════════════════════════════════════════

% 🟢 [linspace]: 等间距采样 → 生成0到2π的100个点
x = linspace(0, 2*pi, 100);
% 🟢 [sin]: 正弦函数 → 对每个点计算sin值
y = sin(x);
% 🟡 [plot]: 画线 → 将点连成曲线
plot(x, y);
```

### Erlang (.erl)
```erlang
% ═══════════════════════════════════════════════════════════════
% 📖 fibonacci.erl — 斐波那契数列
% 🎓 关键概念: module, export, pattern matching, recursion
% 📊 难度: 中级
% ═══════════════════════════════════════════════════════════════

% 🟢 [module]: 模块声明 → Erlang代码组织单元
-module(fibonacci).
% 🟢 [export]: 导出声明 → 暴露函数给外部调用
-export([fib/1]).
% 🟡 [pattern matching]: 按值匹配 → 基础情况直接返回
fib(0) -> 0;
fib(1) -> 1;
% 🟡 [递归]: 自己调用自己 → 大数分解为小数
fib(N) -> fib(N-1) + fib(N-2).
```

### Fortran (.f90)
```fortran
! ═══════════════════════════════════════════════════════════════
! 📖 matrix_mult.f90 — 矩阵乘法
! 🎓 关键概念: program, implicit none, array, matmul, write
! 📊 难度: 中级
! ═══════════════════════════════════════════════════════════════

program matrix_mult
  ! 🟢 [implicit none]: 强制声明 → 不允许未声明的变量
  implicit none
  ! 🟡 [2D array]: 矩阵 → Fortran原生支持多维数组
  real :: A(2,2), B(2,2), C(2,2)
  ! 🟡 [matmul]: 内置矩阵乘法 → Fortran的数学优势
  C = matmul(A, B)
end program matrix_mult
```

### ⚠️ JSON — DO NOT ANNOTATE
```json
{
  "name": "project",
  "version": "1.0"
}
```
JSON does NOT support comments. If you need to annotate a JSON file, create a separate `.md` file instead.

> JSON 不支持注释。如果需要注释 JSON 文件，请创建单独的 `.md` 文件。

### ⚠️ Disambiguation Example — `.m` file

> ### ⚠️ 消歧示例 — `.m` 文件

When you see a `.m` file, you MUST read the content first:

> 看到 `.m` 文件时，必须先读取内容：

**If it's Objective-C:**
```objc
// ═══════════════════════════════════════════════════════════════
// 📖 Person.m — Objective-C 类实现
// 🎓 关键概念: @implementation, @synthesize, method, self
// 📊 难度: 中级
// ═══════════════════════════════════════════════════════════════

@implementation Person
// 🟢 [@synthesize]: 自动生成getter/setter → 属性访问器
@synthesize name;
// 🟡 [self]: 当前对象 → 类似其他语言的this
- (void)sayHello {
    NSLog(@"Hello, %@", self.name);
}
@end
```

**If it's MATLAB:**
```matlab
% ═══════════════════════════════════════════════════════════════
% 📖 solve_equation.m — 方程求解
% 🎓 关键概念: function, syms, solve, double
% 📊 难度: 中级
% ═══════════════════════════════════════════════════════════════

% 🟢 [function]: 函数定义 → MATLAB函数与文件同名
function result = solve_equation(expr)
    % 🟡 [syms]: 符号变量 → 声明符号用于符号计算
    syms x
    % 🟡 [solve]: 求解方程 → 返回符号解
    result = solve(expr == 0, x);
end
```
