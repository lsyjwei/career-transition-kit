# 数据分层 · 开源边界

> 借鉴 career-ops DATA_CONTRACT · Kit 与用户私有严格分离

## 三层模型

| 层 | 内容 | 可分享 |
|----|------|--------|
| **框架** | rubric.template · profile.template · schemas · scripts · docs | ✅ 开源 |
| **样本** | examples/sample-jobs · sample-evaluations · 脱敏 case-study | ✅ 脱敏后 |
| **用户** | profile · jobs-seed · overrides · 深评 · 简历 · 投递状态 | ❌ 永不开源 |

## User Layer（用户私有）

| 类型 | 示例 | 脚本写入规则 |
|------|------|-------------|
| 画像 | profile.json | 仅用户/向导确认后写入 |
| 裁定 | user-overrides.json | 分类/删重立法层 |
| 职位库 | jobs-seed.json | 评估分写回需 verify |
| 产出 | 深评、简历、面试包 | 用户目录 |

**禁止**：脚本在未读 overrides 时覆盖 category/track。

### 硬规则 · 职位库边界

- 用户职位库（`jobs-seed.json` 及真实公司 JD / 深评 / intel）**永不**进入开源 Kit 仓库。
- Kit 内仅允许虚构样例：`docs/examples/sample-jobs.json`（`meta.fictional: true` · `source: kit-demo-only`）。
- 禁止从 `投递工作台/`、`job-search-plan` 复制真实 JD、seed、overrides、简历或投递策略到本仓库。

## System Layer（Kit 开源）

| 类型 | 示例 |
|------|------|
| 权重 | rubric.template.yaml |
| 模式 | `modes/*.md`（LLM 无关 · 单一事实源） |
| Skill | `skill/career-transition/SKILL.md`（Cursor 增强 · M10 同发） |
| 模板 | deep-report-template · story-bank.template |
| 工具 | verify · init_workspace · run_eval |

## 迁移检查清单

发布或开源前确认：

- [ ] 无真实姓名、单位、投递策略
- [ ] 无 BOSS 账号、真实 JD 全文
- [ ] 无具体公司 P0 名单
- [ ] examples/ 全部脱敏
- [ ] publish/ 案例已按 PERSONA 处理

## 参考

- job-search-plan 契约：[`../job-search-plan/evaluation/DATA_CONTRACT.md`](../job-search-plan/evaluation/DATA_CONTRACT.md)
