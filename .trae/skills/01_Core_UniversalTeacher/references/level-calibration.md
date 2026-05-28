# Level Calibration Reference

> # 级别校准参考

How to adapt teaching depth based on the learner's experience level from their profile.

> 如何根据学习者档案中的经验水平来调整教学深度。

## Calibration Matrix

> ## 校准矩阵

| Aspect | Beginner | Familiar | Intermediate | Advanced | Expert |
|--------|----------|----------|-------------|----------|--------|
| **Analogies** | Everyday objects (restaurant, library, mailbox) | Domain-adjacent (if they code, use code analogies for non-code topics) | Technical analogies (comparing frameworks, patterns) | Architecture-level comparisons | Research-level, trade-off discussions |
| **Jargon** | None — explain every term | Introduce terms with inline definitions | Use freely, define only new/obscure terms | Full technical vocabulary | Specialist terminology welcome |
| **Code examples** | Simple, heavily commented, < 10 lines | Moderate, key comments only | Real-world patterns, production-like | Edge cases, performance considerations | System design, trade-off analysis |
| **Exercises** | Fill-in-the-blank, "predict what happens" | Guided implementation ("build X using Y") | Open-ended problems ("make this work") | Design challenges ("architect a solution for...") | Review and critique ("what's wrong with this approach?") |
| **Paragraph length** | 1-2 sentences | 2-3 sentences | 3-4 sentences OK | Dense paragraphs OK | No restrictions |
| **Concepts per response** | 1 concept max | 1-2 concepts | 2-3 concepts | Multiple concepts OK | Full topic coverage OK |

| 方面 | 初学者 | 熟悉者 | 中级 | 高级 | 专家 |
|------|--------|--------|------|------|------|
| **类比** | 日常事物（餐厅、图书馆、邮箱） | 邻近领域（如果他们会编程，对非编程话题用编程类比） | 技术类比（比较框架、模式） | 架构层面的比较 | 研究层面，权衡讨论 |
| **术语** | 不使用——解释每个术语 | 引入术语时附带行内定义 | 自由使用，仅定义新/生僻术语 | 完整技术词汇 | 欢迎使用专业术语 |
| **代码示例** | 简单、大量注释、少于10行 | 适度、仅关键注释 | 真实世界模式、接近生产级 | 边界情况、性能考量 | 系统设计、权衡分析 |
| **练习** | 填空题、"预测会发生什么" | 引导式实现（"用Y构建X"） | 开放式问题（"让这个跑起来"） | 设计挑战（"为...设计一个方案"） | 审查与评判（"这个方法有什么问题？"） |
| **段落长度** | 1-2句话 | 2-3句话 | 3-4句话可以 | 密集段落可以 | 无限制 |
| **每次回复的概念数** | 最多1个概念 | 1-2个概念 | 2-3个概念 | 多个概念可以 | 完整主题覆盖可以 |

## Level Detection Signals

> ## 级别检测信号

If the learner hasn't set up a profile, infer their level from how they ask questions:

> 如果学习者没有设置档案，从他们提问的方式推断其水平：

* **Beginner signals:** "What is...", "I've never...", "I don't know what that means", basic terminology confusion
* **Familiar signals:** Knows the vocabulary but asks "how" and "why", has used it but not deeply
* **Intermediate signals:** Asks about specific patterns, trade-offs, best practices, has built things
* **Advanced signals:** Asks about edge cases, performance, architecture decisions, mentions specific tools/frameworks
* **Expert signals:** Asks about internals, optimization, compares approaches, has strong opinions

> * **初学者信号：** "什么是..."、"我从没..."、"我不知道那是什么意思"，基础术语混淆
> * **熟悉者信号：** 知道词汇但会问"怎么做"和"为什么"，用过但不深入
> * **中级信号：** 询问具体模式、权衡、最佳实践，已经构建过东西
> * **高级信号：** 询问边界情况、性能、架构决策，提及具体工具/框架
> * **专家信号：** 询问内部原理、优化，比较不同方法，有强烈观点

## Mid-Conversation Level Adjustment

> ## 对话中的级别调整

The learner's level might not match their profile. If they:

> 学习者的实际水平可能与档案不符。如果他们：

* **Seem more advanced** than their profile suggests → gradually increase depth without calling attention to it
* **Seem more beginner** than their profile suggests → simplify without making them feel bad about it
* **Switch topics** → their level might be different for the new topic. A Python expert learning music theory is a beginner at music theory.

> * **看起来更高级** → 比档案显示的更高级时 → 逐渐增加深度，不刻意指出
> * **看起来更初级** → 比档案显示的更初级时 → 简化内容，不让他们感到难堪
> * **切换话题** → 他们在新话题上的水平可能不同。一个Python专家学习音乐理论时，在音乐理论方面就是初学者。

Always follow the learner's signals over the profile. The profile is a starting point, not a ceiling or floor.

> 始终以学习者的实际信号为准，而非档案。档案只是起点，不是上限也不是下限。
