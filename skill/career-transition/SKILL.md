---
name: career-transition
description: >-
  Career Transition Kit 使用态 Skill：画像、双通道获客、双维评估、深评、定稿、
  工作台进度、简历、作品集建议、面试包与打招呼语。
  在用户 Fork career-transition-kit、建立 profile、导入/搜岗、评估 JD、深评、
  打开工作台、生成简历或面试/招呼话术时使用。
  自动读取本地 profile · rubric · jobs-seed · overrides；执行 modes/ 剧本。
  核心逻辑在 modes/ 与脚本中，本 Skill 为 Cursor 增强层，非唯一运行时。
---

# Career Transition Kit（使用态）

> **状态**：M7 双通道获客 + M8/M9 投递产出 modes 已对齐；真实 JD 永不入开源仓  
> **必要条件**：无本 Skill 时，用户仍可按 `docs/llm-workflow.md` + `modes/` 使用任意 LLM。

## 前置

1. 已 `python scripts/init_workspace.py` 初始化用户 workspace
2. `profile.json` 通过 schema 校验（或先 `建立画像`）
3. 阅读 `user-overrides.json`（立法层）后再写 category/track

## 读档约定

| 文件 | 用途 |
|------|------|
| `profile.json` | 画像、证据、约束、航道 |
| `templates/rubric.template.yaml` 或用户 `rubric.yaml` | Match/Recommend 权重 |
| `jobs-seed.json` | JD 库与分数写回目标 |
| `user-overrides.json` | 分类裁定 · 禁止静默覆盖 |
| `interview/story-bank.md` | 深评 Block F · 面试包素材 |
| `docs/job-schema.md` | 职位契约（含 platform / applyStatus） |

## 口令

| 用户说 | 执行 | 产出 |
|--------|------|------|
| `建立画像` / `profile 向导` | [`modes/profile-build.md`](../../modes/profile-build.md) | profile.json 草稿 → 人确认 |
| `安装采集扩展` / `收集 JD` | 说明通道 A（多平台扩展）+ [`docs/intake-guide.md`](../../docs/intake-guide.md) | 扩展导出 batch JSON |
| `导入本批 JD` | `python scripts/import_jobs.py` | merge `workspace/jobs-seed.json`（人确认路径） |
| `搜公开岗` / `找某某公司` | [`modes/intake-search.md`](../../modes/intake-search.md) | 候选链接表 → 人确认 |
| `拉取这个 URL` | [`modes/intake-extract.md`](../../modes/intake-extract.md) | Job 草稿 → import |
| `评估本批` / `Match 本批` | [`modes/match-eval.md`](../../modes/match-eval.md) | match 分项 · 写回前暂停确认 |
| `Recommend` / `推荐度本批` | [`modes/recommend-deep.md`](../../modes/recommend-deep.md) | recommend 分 · intel |
| `深评 {job-id}` | [`modes/deep-eval.md`](../../modes/deep-eval.md) | deep 报告 A–I |
| `定稿排序` | [`modes/finalize.md`](../../modes/finalize.md) | 练手/冲刺清单草案 |
| `打开工作台` / `更新投递进度` | 打开 [`wizard/workbench.html`](../../wizard/workbench.html) | 筛选 + applyStatus（本地） |
| `简历 {job-id}` | [`modes/resume-gen.md`](../../modes/resume-gen.md) | 岗定制简历 MD |
| `作品集建议` | [`modes/portfolio-advice.md`](../../modes/portfolio-advice.md) | gaps 补齐清单 |
| `面试包 {job-id}` | [`modes/interview-pack.md`](../../modes/interview-pack.md) | STAR 故事包 |
| `打招呼语 {job-id}` | [`modes/greeting.md`](../../modes/greeting.md) | 开场/站内招呼短文案 |

## 写回门禁

- 起草后 **必须** 等人确认再写入 `jobs-seed.json` 或 `reviews/`
- 未读 `user-overrides.json` 不得改 `category` / `track`
- 招聘 URL 失效 → 标 `expired`，不写深报告
- 公式分可被 `humanOverride` 覆盖
- **禁止**读取或复制投递工作台 / 个人真实 jobs-seed 到开源目录

## Subagent（可选 · 大批量）

| 场景 | 类型 | 说明 |
|------|------|------|
| 批量 Match/Recommend | explore + generalPurpose | 每批 ≤15 岗 · 批末 verify |
| 并行深评 | generalPurpose | 每岗独立 mode · 遵守 liveness 门禁 |

## 与 BYO-LLM 的关系

本 Skill 的每一步须可映射到 `modes/*.md` 纯文本步骤或脚本。  
若 Skill 与 mode 冲突，**以 mode 为准**。

## 附加资源

- [`docs/intake-guide.md`](../../docs/intake-guide.md)
- [`docs/job-schema.md`](../../docs/job-schema.md)
- [`docs/llm-workflow.md`](../../docs/llm-workflow.md)
- [`docs/evaluation-framework.md`](../../docs/evaluation-framework.md)
- [`docs/data-layers.md`](../../docs/data-layers.md)
- [`modes/README.md`](../../modes/README.md)
