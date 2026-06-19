# 山西面试教练

`shanxi-interview` 是一个面向山西省公职类面试备考的 Codex Skill，用于出题、示范作答、互动训练、评分诊断、素材积累和训练复盘。

> 本 README 面向使用者。Skill 的实际行为由 [`SKILL.md`](SKILL.md) 定义。

## 适用范围

支持：

- 山西省公务员结构化面试
- 山西省事业单位面试
- 山西省选调生面试
- 山西省三支一扶等基层项目面试
- 国家公务员考试中山西岗位的面试
- 结构化小组面试
- 无领导小组讨论（仅在用户明确要求或已有材料支持时启用）

不处理行测、申论、公共基础知识等笔试任务。

## 主要功能

### 面试出题

结合全国与山西时政、山西省情和岗位特点生成原创模拟题，支持综合分析、政策理解、观点、漫画、组织管理、应急应变、人际关系、情景模拟、基层治理、岗位认知和结构化小组等题型。

每道题包含题目正文、考试类别、题型、难度、建议时间、核心考点、命题依据、评分要点、答题框架和资料来源。原创内容会明确标记为“原创模拟题”。

### 示范解题

对用户提交的题目进行题型判断和审题，给出答题思路、适合考场口述的完整逐字稿、段落作用、本土案例、预计时长和失分风险。

### 互动训练

通过逐轮提问引导用户完成：

`题型判断 → 关键词 → 身份与任务 → 核心观点 → 答题结构 → 内容展开 → 山西案例 → 完整作答`

每轮通常只提出一至两个关键问题，不会一开始就公布完整答案。连续两次无法推进时才逐步增加提示。

### 评分诊断

默认按百分制评价：

- 审题准确性
- 立场与观点
- 内容完整性
- 分析深度
- 措施可行性
- 逻辑结构
- 语言表达
- 岗位匹配度
- 山西本土化程度
- 时间控制

只有文字稿时，不会臆测音量、真实语速、停顿、仪态、眼神或临场状态。

### 素材与复盘

可整理山西省情、地市案例、政策理论、规范表达、数据材料和高频主题，并依据用户实际提供的训练记录分析优势、短板和分数趋势。不会杜撰不存在的历史记录。

## 默认设置

用户未指定时采用：

| 项目 | 默认值 |
|---|---|
| 考试 | 山西省公务员结构化面试 |
| 地区 | 山西省通用 |
| 难度 | 中等 |
| 思考时间 | 1分钟 |
| 作答时间 | 3分钟 |
| 题目性质 | 原创模拟题 |
| 表达风格 | 自然、稳健、务实，贴近真实考场 |

## 安装

将整个 `shanxi-interview` 文件夹复制到 Codex 的 Skills 目录中。若没有设置 `CODEX_HOME`，默认目录通常为：

- Windows：`$HOME\.codex\skills`
- macOS/Linux：`~/.codex/skills`

### Windows PowerShell

在本项目父目录执行：

```powershell
$skillsRoot = if ($env:CODEX_HOME) {
    Join-Path $env:CODEX_HOME "skills"
} else {
    Join-Path $HOME ".codex\skills"
}

New-Item -ItemType Directory -Force -Path $skillsRoot | Out-Null
Copy-Item -Recurse -Force ".\shanxi-interview" $skillsRoot
```

### macOS/Linux

```bash
skills_root="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_root"
cp -R ./shanxi-interview "$skills_root/"
```

复制完成后，新建 Codex 会话；如果 Skill 没有立即出现，可重启 Codex 后再试。显式调用最可靠。

## 快速开始

在 Codex 中输入：

```text
使用 $shanxi-interview，给我出一道山西省公务员结构化面试综合分析题。
```

也可以一次指定更多条件：

```text
使用 $shanxi-interview，围绕山西能源转型出一道中等难度的原创模拟题。
考试类别：山西省公务员
地区：晋城
思考时间：1分钟
作答时间：3分钟
```

## 使用教程

### 1. 生成模拟题

```text
使用 $shanxi-interview，结合近期山西文旅融合热点，生成3道原创模拟题：
1道综合分析题、1道组织管理题、1道应急应变题。
请给出完整评分要点和答题框架，并标明来源日期。
```

如果任务涉及最新热点，Skill 会优先查询官方来源，并区分“已核验事实”“经验归纳”和“趋势判断”。

### 2. 获取示范逐字稿

```text
使用 $shanxi-interview 解答下面这道题。
请按照3分钟考场作答生成自然、口语化的逐字稿，并指出可能失分点：

【在这里粘贴题目】
```

可进一步限定岗位：

```text
请把答案调整为乡镇基层岗位视角，减少宏观口号，增加可执行措施。
```

### 3. 开启互动训练

```text
使用 $shanxi-interview 对下面这道题进行互动引导。
不要直接给答案，每轮只问我一个关键问题：

【在这里粘贴题目】
```

回答每轮问题即可。若希望结束引导并查看答案，可以说：

```text
我放弃继续作答，请给出完整分析和逐字稿。
```

### 4. 评分和修改

```text
使用 $shanxi-interview 按百分制评价我的答题稿。
请逐项说明扣分依据，给出优化框架和优化版逐字稿。
我的实际作答时长是2分46秒：

【在这里粘贴答题稿或语音转写】
```

若提交的是语音转写文本，应同时提供实际时长。只有提供音频、视频或明确的自我描述后，Skill 才会评价真实语速、音量、停顿和仪态。

### 5. 练习结构化小组

```text
使用 $shanxi-interview 模拟结构化小组面试。
请提供一道三人组题目，并依次模拟：个人作答、点评他人、回应点评。
重点训练点评的准确性和建设性。
```

### 6. 建立山西素材卡

```text
使用 $shanxi-interview，整理5条可以用于面试答题的山西基层治理素材。
每条包含来源、时间、适用主题、适用题型、推荐表达和时效状态。
```

### 7. 训练复盘

```text
使用 $shanxi-interview，根据本次会话中我的全部答题记录进行复盘。
总结擅长题型、薄弱题型、反复问题、素材缺口和下一周训练计划。
```

复盘只能依据当前会话或用户明确提供的历史记录。如果要跨会话分析，请先提交之前的答题稿和评分记录。

## 推荐提示词模板

```text
使用 $shanxi-interview。

任务：[出题 / 示范解题 / 互动训练 / 评分 / 素材整理 / 训练复盘]
考试类别：[山西省公务员 / 事业单位 / 选调生 / 三支一扶 / 国考山西岗位]
地区：[山西省通用或具体地市]
岗位：[可选]
题型：[可选]
难度：[简单 / 中等 / 困难]
思考时间：[可选]
作答时间：[可选]
题目或答题稿：[粘贴内容]
其他要求：[表达风格、训练重点等]
```

## 项目结构

```text
shanxi-interview/
├── SKILL.md
├── README.MD
├── agents/
│   └── openai.yaml
├── references/
│   ├── cognition-playbook.md
│   ├── practical-response-playbook.md
│   ├── organization-playbook.md
│   ├── local-materials.md
│   ├── exam-research.md
│   ├── output-contracts.md
│   ├── source-policy.md
│   └── shanxi-material-bank.md
└── scripts/
    └── validate_materials.py
```

核心文件说明：

- [`SKILL.md`](SKILL.md)：Skill 的工作流程、边界和质量要求。
- [`agents/openai.yaml`](agents/openai.yaml)：Codex 中的显示名称、简介和默认提示词。
- [`references/cognition-playbook.md`](references/cognition-playbook.md)：现象、观点、漫画、演讲与启示题方法。
- [`references/practical-response-playbook.md`](references/practical-response-playbook.md)：应急、人际、舆情、情景模拟与统筹排序方法。
- [`references/organization-playbook.md`](references/organization-playbook.md)：调研、宣传、培训、会议、接待和专项整治方法。
- [`references/shanxi-material-bank.md`](references/shanxi-material-bank.md)：山西热点与素材种子库。
- [`references/source-policy.md`](references/source-policy.md)：来源分级和时效核验规则。

## 素材文件校验

如需自行建立 JSON 或 JSONL 格式的热点素材库，可使用：

```powershell
python scripts/validate_materials.py "path\to\materials.json"
```

素材记录应包含标题、背景、事件日期、发布日期、发布机构、网址、山西关联、考查角度、适用题型、案例、规范表达、时效状态和证据标签等字段。完整格式见 [`references/source-policy.md`](references/source-policy.md)。

## 使用注意事项

- 具体考试形式、题量、时长和计分方式，以当次官方面试公告为准。
- 培训方法属于经验归纳，不代表官方统一评分标准。
- 热点数据可能更新；涉及最新数据时应允许 Codex 联网核验。
- 原创模拟题不会冒充历年真题。
- 该 Skill 不包含原始课件、PPTX 或原始笔记，只保留经过整理的方法论知识。
- README 仅用于说明，不影响 Skill 的运行逻辑。

## 故障排查

### Codex 没有识别 Skill

检查：

1. 文件夹名称是否为 `shanxi-interview`。
2. 文件夹是否位于 `$CODEX_HOME/skills` 或默认的 `~/.codex/skills` 下。
3. 文件夹根目录是否存在 `SKILL.md`。
4. 是否已新建会话或重启 Codex。
5. 是否使用了显式调用 `$shanxi-interview`。

### 回答不够山西本土化

在提示词中补充具体地区和岗位，例如：

```text
地区限定为吕梁市县乡基层岗位，至少使用一个能够核验的本土案例，不要只写“结合山西实际”。
```

### 回答过于模板化

可以追加：

```text
不要机械使用“请示领导—成立小组—宣传总结”模板；围绕题目中的具体障碍和身份权限作答。
```

## 资料时点

Skill 中的山西素材种子库创建于2026年6月。使用具体数据和近期政策时，应重新检查是否存在更新版本。
