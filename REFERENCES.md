# 跨项目引用

> career-transition-guide 不复制 sibling 私有数据，仅引用路径与框架。

## Sibling 项目

| Slug | 路径 | 关系 | 可引用 |
|------|------|------|--------|
| job-search-plan | `../job-search-plan/` | v0.1 个人 OS 运行实例 | 框架文档、脚本设计、publish 案例（脱敏） |
| boss-jd-batch-tool | `../boss-jd-batch-tool/` | JD 采集扩展 | README、inbox 工作流、GitHub v0.1.0 |

## job-search-plan 引用索引

| 用途 | 路径 | 迁移到 Kit？ |
|------|------|-------------|
| 双维评估框架 | `evaluation/README.md` | ✅ → `docs/evaluation-framework.md` |
| 数据契约 | `evaluation/DATA_CONTRACT.md` | ✅ → `docs/data-layers.md` |
| Pipeline 阶段 | `evaluation/PIPELINE.md` | ✅ → `docs/pipeline-stages.md`（摘要） |
| rubric 权重 | `evaluation/rubric.yaml` | 待 M6 模板化 |
| 评估 modes | `evaluation/modes/*.md` | M6 打包引用 |
| 深评模板 | `evaluation/templates/deep-report-template.md` | M6+ 引用 |
| 案例主文 | `publish/job-search-os-case-study.md` | ✅ → `publish/` |
| showcase | `publish/job-search-os-showcase.html` | ✅ → `publish/` |
| 投递工作台 | `投递/投递工作台.html` | 仅演示链接，不迁移数据 |
| **私有** profile | `evaluation/profile.json` | ❌ 仅结构参考 |
| **私有** jobs-seed | `data/jobs-seed.json` | ❌ **永不迁移**（2026-07-21 用户确认） |
| **私有** overrides | `evaluation/user-overrides.json` | ❌ |
| **私有** 深评 | `evaluation/reviews/v2/deep/` | ❌ |
| **私有** 简历 | `简历/` | ❌ 脱敏后才可进 templates |

## 外部

| 资源 | 链接 |
|------|------|
| boss-jd-batch-tool GitHub | https://github.com/lsyjwei/boss-jd-batch-tool |
| career-ops DATA_CONTRACT 参考 | https://github.com/santifer/career-ops/blob/main/DATA_CONTRACT.md |

## 内容运营

| 渠道 | 路径 |
|------|------|
| 小红书素材 | `01-工作/99-日常使用和学习/笔记/内容运营/素材包/job-search-os.md` |
| 账号人设 | 同目录 `PERSONA.md` |

## 同步约定

- job-search-plan Phase ship → 更新本目录 ROADMAP「现状」与 REFERENCES
- Kit 模板定稿 → 回写 job-search-plan 可选采纳（经用户确认）
