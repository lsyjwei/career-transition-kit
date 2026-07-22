# Mode · Portfolio Advice（作品集建议）

> Career Transition Kit · 对照 gaps / JD 证据缺口 · BYO-LLM 可粘贴执行

## 前置输入

- `profile.json`（证据槽、gaps、航道）
- 可选：目标 JD（`jobId` + requirements）或定稿 P0 列表
- 可选：深评缺口结论、已有作品链接列表

## 禁止

- 编造未完成的作品为「已上线」
- 要求把私有仓库密钥、未脱敏客户数据放进作品集
- 一次输出与画像无关的「通用作品集模板」却声称已对齐 gaps
- 未确认前修改 profile 的 evidence 字段

## 输出格式

```markdown
# 作品集建议 · {航道或 jobId} · {日期}

## 1. 证据缺口总览
| 缺口 | 来自 | 严重度 | 现有证据 |
|------|------|--------|----------|

## 2. 补齐清单（按优先级）
### P0 · {标题}
- 目标信号：招聘方会看到什么
- 建议形态：Demo / 文章 / Case Study / 开源小工具 …
- 最小可行范围（1 周内）
- 验收标准（可演示 / 可链接）
- 关联 JD 关键词：...

### P1 · ...

## 3. 叙事建议（投递侧）
- 简历如何引用该作品（见 modes/resume-gen.md）
- 面试 STAR 可挖点（见 modes/interview-pack.md）

## 4. 不做清单
- ...
```

## 用户确认

- 人选择实际要做的 P0；工期与形态以用户为准
- 完成后回写 profile 证据槽（人确认）

## 关联

- 岗定制简历：[`resume-gen.md`](resume-gen.md)
- 打招呼语：[`greeting.md`](greeting.md)
