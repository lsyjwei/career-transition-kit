# 文档迁移清单

> M0 立项 · 2026-06-18  
> 自 job-search-plan → career-transition-guide

## 已迁移

| 源 | 目标 | 说明 |
|----|------|------|
| `job-search-plan/PRODUCT-ROADMAP.md` | `PRODUCT-ROADMAP.md` | 路径更新 · 会话归属本会话 |
| — | `PRD.md` | 新建 · 从 ROADMAP + 用户诉求 consolidated |
| `job-search-plan/publish/*` | `publish/*` | 案例主文 + showcase + README |
| `evaluation/README.md` 框架部 | `docs/evaluation-framework.md` | 脱敏抽象 |
| `evaluation/DATA_CONTRACT.md` | `docs/data-layers.md` | Kit 化表述 |
| `evaluation/PIPELINE.md` 结构 | `docs/pipeline-stages.md` | 摘要 · 不复制个人状态 |
| — | `docs/architecture.md` | 新建 |
| — | `SESSION.md` | Glass 会话说明 |
| — | `.cursor/rules/career-transition-guide-ops.mdc` | 项目 Rule |
| — | `.cursor/skills/career-transition-guide/SKILL.md` | 项目 Skill |

## 未迁移（留 job-search-plan）

| 路径 | 原因 |
|------|------|
| `evaluation/profile.json` | 私有 · M5 从结构生成 template |
| `data/jobs-seed.json` | 私有职位库 |
| `evaluation/user-overrides.json` | 个人裁定 |
| `evaluation/reviews/v2/deep/*` | 深评报告 |
| `简历/*` | 待脱敏后 M8 入 templates |
| `投递/workbench-data.js` | 含真实岗数据 |
| `scripts/*` | 运行实例 · Kit 将写适配层 |

## job-search-plan 保留指针

`job-search-plan/PRODUCT-ROADMAP.md` → 重定向至本会话

## 待 M5+ 迁移

- [ ] `rubric.yaml` → `templates/rubric.template.yaml`
- [ ] profile 结构 → `templates/profile.template.json` + schema
- [ ] `modes/*.md` → Kit `modes/`（M6 · LLM 无关剧本）
- [ ] `skill/career-transition/SKILL.md`（M10 · 引用 modes，与 Kit 同发）
- [ ] `story-bank.md` → `interview/story-bank.template.md`（脱敏）

## 验证

迁移完成后执行：

```
开源边界检查
迁移检查
```

口令见 `SESSION.md`。
