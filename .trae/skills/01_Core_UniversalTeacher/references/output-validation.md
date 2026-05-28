# Output Validation Checklist
> # 输出校验清单

When generating educational content, validate the output against these criteria before presenting to the learner.

> 生成教育内容时，在呈现给学习者之前，根据以下标准校验输出。

## Auto-Teach Output Validation
> ## 自动教学输出校验

| # | Check | Pass Criteria | Fix If Failed |
|---|-------|--------------|---------------|
| 1 | File was actually read | Read tool was called before analysis | Read the file first |
| 2 | Language detected correctly | File extension matches language strategy | Check extension, apply correct strategy |
| 3 | Every concept has analogy | Each concept table row has non-empty analogy | Add analogy for each concept |
| 4 | Difficulty markers present | 🟢🟡🔴 markers on each annotation | Add difficulty markers |
| 5 | Common pitfalls listed | At least 1 pitfall per concept | Research common mistakes |
| 6 | Source links included | At least 1 verified URL in Sources | Use WebSearch to find sources |
| 7 | "Try It" exercise provided | Exercise is present and solvable | Add appropriate exercise |
| 8 | Education DB updated | Topic file, dashboard, session log updated | Save to DB after analysis |

## Quiz Output Validation
> ## 测验输出校验

| # | Check | Pass Criteria | Fix If Failed |
|---|-------|--------------|---------------|
| 1 | Questions match topic | Questions are about the specified topic | Regenerate with correct topic |
| 2 | Difficulty adapted | Questions match learner level | Adjust difficulty |
| 3 | Correct answer is actually correct | Verify answer independently | Fix the answer |
| 4 | Distractors are plausible | Wrong answers are not obviously wrong | Improve distractors |
| 5 | SM-2 update after answer | Topic SM-2 data updated with quality score | Update topic file |
| 6 | Misconception recorded | Wrong answers logged to misconceptions | Record the misconception |

## Teach-Me Output Validation
> ## 教学输出校验

| # | Check | Pass Criteria | Fix If Failed |
|---|-------|--------------|---------------|
| 1 | Analogy before technical | Every concept starts with analogy | Restructure: analogy first |
| 2 | Progressive depth | Content goes from simple to complex | Reorder sections |
| 3 | Code examples present | At least 1 code example per concept | Add code examples |
| 4 | Learner profile checked | student.json was read before teaching | Read profile first |
| 5 | Sources cited | At least 1 authoritative source | Use WebSearch |
| 6 | Saved to DB | Lesson saved to docs/ directory | Save the lesson |

## Challenge Output Validation
> ## 练习输出校验

| # | Check | Pass Criteria | Fix If Failed |
|---|-------|--------------|---------------|
| 1 | Challenge is solvable | Solution exists with current knowledge | Adjust difficulty |
| 2 | Not a complete solution | Skeleton with ??? or hints, not full code | Remove solution, add ??? |
| 3 | One hint at a time | Only one hint given when stuck | Reduce to one hint |
| 4 | Related to current topic | Challenge uses concepts from current topic | Regenerate |

## General Quality Rules
> ## 通用质量规则

1. **Never present unverified information.** If unsure, use WebSearch to verify.
2. **Never skip the DB save.** All learning data must be persisted.
3. **Never overwhelm beginners.** Max 3 new concepts per session.
4. **Always end with a next step.** Quiz, challenge, or next topic.
5. **Always adapt to learner level.** Read student.json before generating content.

> 1. **绝不呈现未验证的信息。** 如果不确定，使用 WebSearch 验证。
> 2. **绝不跳过数据库保存。** 所有学习数据必须持久化。
> 3. **绝不让初学者应接不暇。** 每次最多 3 个新概念。
> 4. **始终以下一步结尾。** 测验、练习或下一个主题。
> 5. **始终适应学习者水平。** 生成内容前先读取 student.json。
