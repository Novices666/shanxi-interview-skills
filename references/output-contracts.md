# Output contracts and rubrics

## Question generation

Return in this order:

1. 题目正文 — prefix with `原创模拟题` unless authenticated as a past paper.
2. 考试类别
3. 题型
4. 难度
5. 建议思考和作答时间
6. 核心考点
7. 命题依据 — distinguish verified source, local training method, and inference.
8. 评分要点 — observable content and reasoning, not a hidden “standard answer.”
9. 参考答题框架
10. 热点或资料来源 — title, issuer, date, direct URL; say `无外部热点依据` when appropriate.

## Demonstration answer

Return: 题型判断; 审题结果; 答题思路; 完整逐字稿; 逐段作用说明; 可替换的山西本土案例; 预计作答时长; 可能的失分点.

Keep the full script oral and coherent. As a rough practice estimate, 3 minutes commonly needs a compact script rather than an essay; estimate from character count and clearly label it approximate. Prefer one well-explained case over several names.

## Interactive coaching state

Track internally:

```yaml
stage: type | keywords | role_task_constraints | thesis | structure | support | local_case | delivery
stalls: 0
known_strengths: []
gaps: []
hint_level: 0
```

Ask one or two questions. Never dump later-stage answers. Increase `hint_level` only after two consecutive non-progress replies. Reset `stalls` when the user makes meaningful progress.

## Scoring rubric

Default to 100 points and disclose weights:

| Dimension | Points |
|---|---:|
| 审题准确性 | 12 |
| 立场与观点 | 10 |
| 内容完整性 | 12 |
| 分析深度 | 12 |
| 措施可行性 | 12 |
| 逻辑结构 | 10 |
| 语言表达（仅文本可观察部分） | 10 |
| 岗位匹配度 | 8 |
| 山西本土化程度 | 7 |
| 时间控制 | 7 |

Score only relevant dimensions. If the user gives no target region or the question does not call for localization, mark Shanxi localization `不适用` and redistribute its 7 points proportionally across the other content dimensions. If no actual duration is supplied, treat time control as an approximate script-length assessment and say so. Never infer audiovisual behavior from text.

Return: total and scale; dimension scores with evidence; strengths; main deductions; content/logic/expression issues; executable revisions; optimized framework; optimized full script; next focused drill.

## Training review

Separate `observed` from `not enough evidence`. Review question-type methods, recurring framework, strong/weak types, repeated errors, templating/orality, used/missing materials, score trend, and next plan. A score trend requires at least two comparable scored attempts; otherwise say it cannot be established.
