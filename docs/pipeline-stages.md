# Pipeline 阶段

> 五阶段流水线 + 人机门禁（从 job-search-plan 抽象）

## 流程

```
采集 Intake → Match 匹配 → Recommend 推荐 → 深评 Deep → 定稿 Finalize → 投递工作台
```

## 阶段表

| Phase | 核心问题 | 关键产出 | 人机分工 |
|-------|----------|----------|----------|
| 0 基础设施 | 数据从哪来 | jobs-seed · batch · rubric | 人定 schema · AI 写导入 |
| 1 Match | 有多 fit | match-report · 分类 | 人确认 category · AI 批分 |
| 2 Recommend + 深评 | 值不值得投 | Recommend 分 · A–I 报告 | 人设 overrides · AI 检索+深评 |
| 3 定稿 | 先投什么 | 练手批次 → 冲刺序 | **人裁定策略** · AI 生成清单 |
| 4 交付 | 日常怎么用 | 投递工作台 | 人验 UX · AI 迭代 |

## 门禁原则

- Phase 未 `confirmed` 不进入下一阶段
- 用户 overrides 为立法层，脚本不得静默覆盖
- 每结论可追溯到 rubric / 深评 / 裁定记录

## Kit 扩展（本会话 roadmap）

| Phase | Kit 模块 |
|-------|----------|
| 前期 | M5 画像 · M6 评估模板 · M7 检索 |
| 后期 | M8 简历 · M9 面试包 |

个人实例 PIPELINE 实时状态：[`../job-search-plan/evaluation/PIPELINE.md`](../job-search-plan/evaluation/PIPELINE.md)
