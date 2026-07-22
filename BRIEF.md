# BRIEF — 转行全流程向导（Career Transition Kit）

> 将 job-search-plan 验证的转行求职流程产品化为他人可用的工具包。

## 背景

个人求职 OS（v0.1）已在 job-search-plan 跑通。用户需要独立 **Agent 会话** 承载 PRD、路线图与 Kit 化实现，与日常评岗实例解耦。

## 产品愿景

- **前期**：个人画像建立 · 能力评估体系 · 职位检索
- **后期**：简历生成 · 面试话术
- **远期**：v1.0 可 Fork 的 `career-transition-kit`

## 约束

- 技术栈：Python + 静态 HTML（延续 job-search-plan）
- 数据：本地 JSON · 零数据库
- 隐私：用户数据不进 Kit 开源仓
- **AI**：任意大模型可用（**必要**）· `modes/` 纯文本剧本 · Cursor Skill 与 Kit **同发**
- 不做：爬虫 · SaaS · 自动代投

## Success Criteria

### M0（立项）
- [x] 新建 `projects/career-transition-guide/`
- [x] PRD + ROADMAP + SESSION + Rule + Skill
- [x] 框架文档迁移至 `docs/`
- [x] publish 案例迁移（脱敏）
- [x] PROJECTS.md 登记

### M5（已完成 2026-06-20）
- [x] profile.template + schema + 向导 v0
- [x] 脱敏 sample profile 通过校验
- [x] profile-guide 文档

### M6（已完成 2026-07-21）
- [x] modes/ 全套剧本 + rubric.template
- [x] BYO-LLM：虚构样本可跑规则分（真实 JD 库不迁移）
- [x] sample-jobs 明确 `fictional: true` · 无私有职位库

### M10（发布）
- [ ] skill/career-transition 与 modes 同源同发
- [ ] byo-llm-walkthrough 端到端样例

## 参考

- 个人实例：[`../job-search-plan`](../job-search-plan)
- 采集工具：[`../boss-jd-batch-tool`](../boss-jd-batch-tool)
- 案例：[`publish/job-search-os-case-study.md`](publish/job-search-os-case-study.md)
