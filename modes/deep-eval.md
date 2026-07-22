# Mode · Deep Eval（深评 A–I）

> Career Transition Kit · 行业无关 · BYO-LLM 可粘贴执行  
> 通用模板：勿写入年龄、个人特殊约束口号等私有条款；此类信息仅从用户 `profile.json` 读取。

## 前置输入

- 目标 `jobId` 的完整 JD
- `profile.json`
- 已有 Match / Recommend 分（若有）
- 可选：`interview/story-bank.md` 或证据摘要
- 可选：公开可核验的公司/薪酬信息（注明来源日期）

## 禁止

- JD / 链接已失效时：**不写**完整深报告；仅标 `expired` 并停止
- 未读 `user-overrides.json` 不得改 `category` / `track`
- 不得复制或依赖用户私有职位库、真实投递策略、未脱敏简历全文
- 不得捏造薪酬区间或「内部编制」却不标注置信度

## 输出格式

输出一份 Markdown 深报告，块标题固定为 **A–I**（可按岗裁剪小节，但保留块号）：

| 块 | 标题 | 内容要点 |
|----|------|----------|
| A | 岗位快照 | 公司/职能一句话、汇报线（若可知）、核心交付 |
| B | JD 逐条对照 | 每条要求 → profile 证据 / 缺口 / 话术方向 |
| C | 双维分复盘 | Match/Recommend 分项是否合理；建议微调 |
| D | 薪酬与级别 | 公开区间 vs 个人底线；置信度 low/mid/high |
| E | 工作强度与节奏 | 可观察信号；未知则写「待面询」 |
| F | 面试故事映射 | 3–5 个 STAR 候选，链到 story-bank 或证据 |
| G | 僵尸岗 / 风险 | 招聘活跃度、HC 可疑信号、替代路径 |
| H | 准备清单 | 投前 3–7 项可执行准备（Demo、文档、对标题） |
| I | 结论与下一步 | 建议动作：冲刺 / 练手 / 观望 / 放弃 + 一句话理由 |

文首 YAML 或元信息建议：

```yaml
jobId: ""
deepEvalVersion: "1.0"
status: "draft"   # draft | confirmed | expired
matchTotal: null
recommendTotal: null
```

## 用户确认

- `status: draft` 起草后暂停；人确认后改为 `confirmed` 再写入 `reviews/`
- 人可删改任一 A–I 块；AI 不得在未确认时覆盖已 confirmed 报告
