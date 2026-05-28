# Question Templates
> # 题目模板

## Template 1: Concept Recall
> ## 模板 1：概念回忆

**Format:** "What is [concept]? Explain in your own words."
**Adaptation:**
- Beginner: "Explain [concept] as if talking to a friend"
- Intermediate: "Compare [concept] with [related concept]"
- Advanced: "Explain the internal implementation of [concept]"

## Template 2: Code Prediction
> ## 模板 2：代码预测

**Format:** Show code, ask "What does this output?" or "What error will this produce?"
**Example:**
```rust
let x = String::from("hello");
let y = x;
println!("{}", x); // What happens?
```

## Template 3: Fill in the Blank
> ## 模板 3：填空题

**Format:** Show code with `???`, ask to fill in
**Example:**
```rust
let mut s = String::new();
io::stdin().read_line(???).expect("Failed");
```

## Template 4: Bug Identification
> ## 模板 4：Bug 识别

**Format:** Show broken code, ask "What's wrong?"
**Example:**
```rust
let v = vec![1, 2, 3];
v.push(4); // What's wrong?
```

## Template 5: Concept Application
> ## 模板 5：概念应用

**Format:** "Given [scenario], which approach would you use and why?"
**Example:** "You need to share data between threads. Would you use Arc<Mutex<T>> or Arc<RwLock<T>>? Why?"

## Difficulty Scaling

| Level | Question Type | Hint Level |
|-------|-------------|-----------|
| Beginner | Recall, Fill-in-blank | Full hints |
| Intermediate | Prediction, Bug ID | Partial hints |
| Advanced | Application, Design | No hints |
