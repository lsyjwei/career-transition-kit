# PLAN — career-transition-guide

> 转行全流程向导 · Kit 产品化里程碑  
> 个人实例运行见 [`../job-search-plan/PLAN.md`](../job-search-plan/PLAN.md)

## 里程碑

| # | 里程碑 | 验收标准 | 状态 |
|---|--------|----------|------|
| M0 | 项目立项 + 文档迁移 | PRD · ROADMAP · SESSION · Rule · Skill · docs/ | **completed** |
| M5 | Profile Builder | template + schema + 向导 · 新用户 15min 产出 profile | **completed** |
| M6 | Evaluation System | rubric.template + modes/ + 虚构样本 + run_eval · **不含真实 JD 库** | **completed** |
| M7 | Job Search | 工作台筛选 + search_jobs + inbox 文档一体化 | planned |
| M8 | Resume Generator | profile→简历 + JD 定制 · 1 岗 ≤10min 可投递 | planned |
| M9 | Interview Pack | story-bank 模板 + gen_interview_pack | planned |
| M10 | v1.0 Kit 发布 | 开源仓 + README + Skill · **发布前须用户新会话试用通过** | **completed (v0.1.0 · 2026-07-22)** |

> 完整版本说明：[`PRODUCT-ROADMAP.md`](PRODUCT-ROADMAP.md)

## M5 拆解（下一优先）

- **目标**：`templates/profile.template.json` + `templates/profile.schema.json` + 画像向导 v0
- **验收**：
  - [x] schema 校验通过
  - [x] 向导产出合法 profile（脱敏样例 included）
  - [x] `docs/profile-guide.md` 字段说明完整
- **Subagent**：
  - explore：对照 job-search-plan profile.json 字段
  - generalPurpose：模板 + 向导 HTML/CLI
  - shell：schema 校验脚本

## M6 拆解（已完成 · 2026-07-21）

- **目标**：`modes/` 框架剧本 + `rubric.template.yaml` + `run_eval.py` + **虚构** sample-jobs
- **硬约束（用户 2026-07-21）**：
  - ❌ **禁止**复制/迁移 job-search-plan 的 `jobs-seed`、真实公司 JD、投递批次、深评报告
  - ✅ 仅提供 ≤10 条**完全虚构**的 sample JD，供 rubric 校准与 BYO-LLM 演示
  - ✅ 开源仓用户须自备 JD（导入自己的采集结果）
- **验收**：
  - [x] 7 份 mode 剧本齐全（行业无关、无私有策略）
  - [x] `docs/examples/sample-jobs.json` 为虚构数据，可追溯「非真实库」
  - [x] `run_eval.py` 对虚构样本跑通规则分（城市/薪资档）
  - [x] `docs/data-layers.md` 明确职位库永不入开源仓
- **Subagent**：
  - explore：modes/rubric 结构（只读结构，不读真实 JD 全文）
  - generalPurpose：modes + rubric + 虚构样本 + run_eval
  - shell：校验脚本试跑

## M10 拆解（发布 · lite 进行中）

- **目标**：可试用的 Kit 骨架 + 使用说明；**暂不 GitHub push**，待用户新会话试用签字
- **硬约束**：
  - ❌ 真实职位库永不入仓
  - ⛔ **发布门禁**：用户须新开会话按 [`试用使用说明.md`](试用使用说明.md) 走通并确认后，才可 `@github-publish`
- **验收（lite）**：
  - [x] README 快速开始 ≤30min
  - [x] `试用使用说明.md` 供用户审阅与新会话试用
  - [x] `init_workspace.py` + `.gitignore` + License 草案
  - [x] 开源边界检查清单可跑（`docs/PRE-RELEASE-CHECKLIST.md`）
  - [ ] 用户试用反馈：pass → 才进入正式发布
  - [ ] **试用热修（2026-07-22）**：向导证据槽去 Demo/PM 方向偏见；「在线预览」弹窗拦截兜底可打开
- **不做（本轮）**：GitHub 创建仓库、push、Release

## 任务 backlog

- [ ] `scripts/init_workspace.py` 用户目录初始化
- [ ] `templates/rubric.template.yaml`
- [ ] `modes/` 全套（M6）
- [ ] `skill/career-transition/SKILL.md`（M10 · 引用 modes）
- [ ] `docs/examples/sample-jobs.json`（脱敏）
- [ ] `docs/examples/byo-llm-walkthrough.md`（M10）
- [ ] M7 设计稿：工作台筛选交互
- [ ] M10 仓库拆分方案文档

## 风险与决策

| 项 | 说明 | 决策 |
|----|------|------|
| 脚本双份维护 | job-search-plan 已有 20+ 脚本 | Kit 写适配层，核心逻辑引用 sibling |
| 私有数据误迁移 | 开源泄漏 | MIGRATION.md + 开源边界检查口令 |
| 范围膨胀 | M8/M9 依赖深评质量 | v0.3 前不阻塞 M5–M7 |
| LLM 绑定 Cursor | 非 Cursor 用户无法用 | **modes 为单一事实源**；Skill 仅增强层（2026-06-20 决策） |

## 不做

- v1.0 前不上云
- 不复制 job-search-plan 私有数据到本项目
- 不在本项目批量跑个人评岗
