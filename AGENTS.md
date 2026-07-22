# 转行全流程向导 — Agent 编制

## 项目类型

**产品化 + 文档驱动** — 将已验证的个人 OS 抽象为可分发 Kit（M5–M10）

## 与 sibling 会话分工

| 会话 / 项目 | 职责 |
|-------------|------|
| **job-search-plan 会话（主运维线）** | **职位库更新、评估、定稿、投递工作台** |
| **本会话** · career-transition-guide | PRD、模板、向导、Kit 文档、开源打包 |
| boss-jd-batch-tool | JD 采集 Chrome 扩展 |
| 小红书内容运营策略 | 对外内容（素材来自 publish/） |

> 用户约定：职位库日常运维在 job-search-plan 线持续推进；本会话专注 Kit 产品化。

## Subagent 策略

| 场景 | Subagent | 备注 |
|------|----------|------|
| 对照 job-search-plan 框架 | explore | readonly · medium |
| 模板/向导/文档实现 | generalPurpose | 遵守 data-layers 开源边界 |
| schema 校验 / 脚本试跑 | shell | — |
| M10 发布前审查 | bugbot | 扫描私有数据泄漏 |

## 本项目不做

- 修改 job-search-plan / 投递工作台 的 jobs-seed / overrides / 深评
- **迁移或开源真实职位库**（仅虚构 sample-jobs ≤10）
- 复制未脱敏 profile、简历、投递策略
- 替代 job-search-plan 做**职位库日常更新与评估**（用户约定由 job-search-plan 会话负责）
- v1.0 前上云 SaaS

## 派发记录

| 日期 | Subagent | 任务摘要 | 结果 |
|------|----------|----------|------|
| 2026-06-18 | Lead 直写 | M0 立项：PRD/SESSION/Rule/Skill/docs 迁移 | completed |
| 2026-06-20 | explore | M5：profile 字段清单对照 job-search-plan | completed |
| 2026-07-21 | Lead | M6 启动：硬约束「不迁移真实 JD 库」写入 PLAN/STATUS | completed |
| 2026-07-21 | generalPurpose | M6：rubric · modes×7 · 虚构 sample-jobs · run_eval | completed |
| 2026-07-21 | Lead | M10-lite：试用门禁 · 试用使用说明.md | completed |
| 2026-07-21 | generalPurpose | M10-lite：init_workspace · LICENSE · README · checklist | completed |
| 2026-07-22 | generalPurpose | 试用热修：向导证据去偏见 + 预览打不开 | completed |
| 2026-07-22 | generalPurpose | 向导：步骤2增删条目 + 步骤点可点击跳转 | completed |
| 2026-07-22 | generalPurpose | 向导 UI：去 JSON 预览 + 暖色去 AI 化 | completed |
| 2026-07-22 | generalPurpose | Daylight Studio 推翻重做 + 氛围图 | completed |
| 2026-07-22 | shell | GitHub 公开仓 + Release v0.1.0 | completed |
| 2026-07-22 | Lead | 看板 shipped + 素材包 career-transition-kit | completed |
| 2026-07-22 | generalPurpose | M7–M9 Kit：schema/import/modes/工作台/口令（双通道计划） | completed |


