# PLAN — career-transition-guide

> 转行全流程向导 · Kit 产品化里程碑  
> 个人实例运行见 [`../job-search-plan/PLAN.md`](../job-search-plan/PLAN.md)（**勿复制其真实 JD**）

## 里程碑

| # | 里程碑 | 验收标准 | 状态 |
|---|--------|----------|------|
| M0 | 项目立项 + 文档迁移 | PRD · ROADMAP · SESSION · Rule · Skill · docs/ | **completed** |
| M5 | Profile Builder | template + schema + 向导 · 新用户 15min 产出 profile | **completed** |
| M6 | Evaluation System | rubric.template + modes/ + 虚构样本 + run_eval · **不含真实 JD 库** | **completed** |
| M7a | Schema + Import | job-schema · import_jobs · intake-guide · 虚构 batch 自测 | **completed** |
| M7b | AI Intake modes | intake-search · intake-extract · modes README | **completed** |
| M7c | Workbench 模板 | 本地 HTML 读 jobs-seed 风格 JSON · 筛选 + applyStatus | **completed** |
| M8 | Resume + Portfolio | resume-gen + portfolio-advice · 交叉引用 | **completed**（modes） |
| M9 | Interview + Greeting | interview-pack + greeting · Skill 口令 | **completed**（modes） |
| M10 | v1.0 Kit 发布 | 开源仓 + README + Skill · **发布前须用户新会话试用通过** | **completed (v0.1.0 · 2026-07-22)** |

> 完整版本说明：[`PRODUCT-ROADMAP.md`](PRODUCT-ROADMAP.md)  
> **M7 总述**：双通道获客（A 多平台手动 · B AI 公开）· 归一 jobs-seed · 工作台进度。

## M5 拆解（已完成）

- **目标**：`templates/profile.template.json` + `templates/profile.schema.json` + 画像向导 v0
- **验收**：
  - [x] schema 校验通过
  - [x] 向导产出合法 profile（脱敏样例 included）
  - [x] `docs/profile-guide.md` 字段说明完整

## M6 拆解（已完成 · 2026-07-21）

- **目标**：`modes/` 框架剧本 + `rubric.template.yaml` + `run_eval.py` + **虚构** sample-jobs
- **硬约束**：
  - ❌ **禁止**复制/迁移 job-search-plan 的 `jobs-seed`、真实公司 JD、投递批次、深评报告
  - ✅ 仅提供 ≤10 条**完全虚构**的 sample JD
- **验收**：
  - [x] 评估链 mode 剧本齐全
  - [x] `docs/examples/sample-jobs.json` 为虚构数据
  - [x] `run_eval.py` 对虚构样本跑通规则分
  - [x] `docs/data-layers.md` 明确职位库永不入开源仓

## M7a 拆解（本迭代）

- **目标**：统一职位契约 + 双通道说明 + batch 导入合并
- **交付**：
  - `docs/job-schema.md` · `templates/job.schema.json`
  - `scripts/import_jobs.py`（统一 batch JSON 含 `platform` → merge `workspace/jobs-seed.json`）
  - `docs/intake-guide.md`（通道 A / B）
  - 虚构 batch 样例：`docs/examples/sample-batch-import.json`
- **验收**：
  - [x] 虚构 batch（≥2 平台）导入合并成功
  - [x] 同 `platform`+`sourceUrl` 再导入不重复
  - [x] 映射到评岗八元组 + `sourceType: manual-{platform}`

## M7b 拆解（本迭代）

- **目标**：通道 B 剧本
- **交付**：`modes/intake-search.md` · `modes/intake-extract.md` · 更新 `modes/README.md`
- **验收**：
  - [x] 口述搜岗 / URL 抽取 / ATS 说明可按 mode 执行（不要求真人平台 E2E）

## M7c 拆解（本迭代）

- **目标**：Kit 内本地工作台模板（无私有真实数据）
- **交付**：`wizard/workbench.html` + `docs/examples/sample-workbench-jobs.json`
- **验收**：
  - [x] file input / localStorage 可读 jobs-seed 风格 JSON
  - [x] 筛选 + `applyStatus` 可改且不丢（localStorage）

## M8–M9 拆解（本迭代 · modes）

- **M8**：`modes/portfolio-advice.md`；`resume-gen.md` 交叉引用作品集/招呼
- **M9**：`modes/greeting.md`；扩展 `interview-pack.md` 指向打招呼
- **Skill**：`skill/career-transition/SKILL.md` 口令表含获客/工作台/作品集/打招呼
- **验收**：
  - [x] 口令表与 PRD 全链路一致
  - [x] 无私有真实数据入仓

## M10 拆解（发布 · lite 已完成）

- **目标**：可试用的 Kit 骨架 + 使用说明
- **验收（lite）**：
  - [x] README 快速开始 ≤30min
  - [x] `试用使用说明.md`
  - [x] `init_workspace.py` + `.gitignore` + License
  - [x] 开源边界检查清单
  - [x] 用户试用签字 + GitHub v0.1.0

## 风险与决策

| 项 | 说明 | 决策 |
|----|------|------|
| 私有数据误迁移 | 开源泄漏 | data-layers + 仅虚构样例自测 |
| 通道 A 扩展另仓 | Kit 不实现四站 extractor | Kit 只做契约/import；扩展仓另迭代 |
| 总 Skill 另仓 | 全链路编排 | 本仓维护 `skill/career-transition` 草案口令 |
| LLM 绑定 Cursor | 非 Cursor 用户无法用 | **modes 为单一事实源** |

## 不做

- v1.0 前不上云
- 不复制 job-search-plan / 投递工作台私有数据到本项目
- 不在本项目批量跑个人真实评岗
- 不做端到端真人平台测试（本轮用虚构样例）
- 不改计划文件本身；不 git commit（除非用户要求）
