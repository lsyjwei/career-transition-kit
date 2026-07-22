# PRD — Career Transition Kit（转行全流程向导）

> **版本**：0.3-draft · **维护**：转行全流程向导会话  
> **单一事实源**：需求变更先改本文，再同步 ROADMAP / PLAN

---

## 1. 产品概述

### 1.1 问题

转行求职者在 100+ JD 场景下面临：决策疲劳、工具断裂（采集/评估/投递分散）、「想去」≠「该去」的双维冲突。现有表格或一次性 AI 总结无法追溯、无法复用。

### 1.2 解决方案

**Career Transition Kit** — 本地可跑的转行决策工具包。产品闭环：

```
画像 / 方向 → 双通道获客建 JD 库 → 综合评估（Match / Recommend / 深评）
  → 个人工作台（筛选 + 投递进度）→ 按岗简历 · 作品集建议 · 面试话术 · 打招呼语
```

```mermaid
flowchart TB
  Profile[画像评估_明确方向]
  Intake[大量检索JD_建库]
  Eval[综合评估_Match_Recommend_深评]
  Bench[个人工作台_投递进度]
  Resume[按JD生成简历]
  Portfolio[作品集建议]
  Interview[面试话术_打招呼语]
  Profile --> Intake --> Eval --> Bench
  Bench --> Resume
  Bench --> Portfolio
  Bench --> Interview
```

### 1.3 目标用户

| 用户 | 场景 |
|------|------|
| **Primary** | 在职转行者（有明确目标航道，需系统化投递） |
| **Secondary** | Vibe Coding 学习者（希望 Fork 一套可复现工作流） |

### 1.4 验证依据

v0.1 已在 [`job-search-plan`](../job-search-plan) 个人实例验证：150+ 岗入库、全量深评、投递工作台交付（见 `publish/` 案例）。个人运行数据**永不**进入本开源仓。

### 1.5 形态 C · 三仓并存

| 仓 | 职责 |
|----|------|
| **career-transition-kit**（本仓） | 契约 · modes · 脚本 · 工作台模板 · Skill 草案 |
| **多平台采集扩展**（由 boss-jd-batch-tool 演进） | 通道 A：详情页手动收集 → 统一 batch JSON |
| **总 Skill 包仓**（另仓） | 全链路口令编排，引用本 Kit 与扩展 |

---

## 2. 产品目标

| 目标 | 指标 |
|------|------|
| 他人可用 | Fork 后 **30 分钟**跑通画像 → 导入样例 → 评估 → 工作台首屏 |
| 决策可追溯 | 每岗结论可追溯到 rubric / 深评 / 用户裁定 |
| 隐私默认本地 | 用户数据不出本机；开源仅框架+脱敏/虚构样本 |
| 零运维 MVP | 无数据库；静态 HTML + Python 脚本 |
| **LLM 无关** | 核心流程不依赖 Cursor；任意大模型 + `modes/` 剧本可完成评估链 |
| **双通道获客** | 通道 A 多平台手动采集 + 通道 B AI 公开拉取，归一 `jobs-seed` |
| **双通道交付** | Kit（modes + 脚本）与 Cursor Skill **同发**；Skill 为增强非前提 |

---

## 3. 功能模块

### 3.1 前期·准入（v0.2）

#### F1 · 个人画像建立（M5）

| 项 | 说明 |
|----|------|
| 用户故事 | 作为转行者，我希望通过向导填写背景/证据/约束/目标航道，生成合法 profile |
| 输入 | 问答式向导或表单 |
| 输出 | `profile.json`（通过 schema 校验） |
| 验收 | 新用户无代码经验，15 分钟内产出可用 profile |

#### F2 · 能力评估体系（M6）

| 项 | 说明 |
|----|------|
| 用户故事 | 作为使用者，我希望用统一 rubric 对 JD 打 Match/Recommend 双维分 |
| 输入 | profile + jobs-seed + rubric.template |
| 输出 | 分项分、档位、gap 清单 |
| 验收 | 10 条样本 JD 校准通过；可换 profile 复跑 |

### 3.2 前期·获客（v0.3 · M7 双通道）

#### F3 · 双通道职位获客（M7）

| 通道 | 说明 | 落点 |
|------|------|------|
| **通道 A** | 用户在国内求职站**详情页**手动点「收集」→ 统一 batch JSON → `import_jobs.py` | 多平台扩展仓 + Kit import |
| **通道 B** | 官网/ATS/用户给 URL/口述检索 → AI 抽取 → 归一 | `modes/intake-search` · `intake-extract` |

**通道 A 首波平台**（可插拔）：BOSS 直聘 · 智联招聘 · 前程无忧 · 猎聘。禁止未授权爬取与官方私有 API。

| 子里程碑 | 交付 |
|----------|------|
| **M7a** | `job-schema` · `import_jobs.py` · `intake-guide.md`（含多平台 batch） |
| **M7b** | `modes/intake-search.md` · `modes/intake-extract.md` |
| **M7c** | 本地工作台模板（筛选 + `applyStatus`；无私有真实数据） |

统一职位契约见 [`docs/job-schema.md`](docs/job-schema.md)。导入去重键：`platform` + `sourceUrl`。

### 3.3 中期·决策（v0.1 已验证 · 实例在 job-search-plan）

| 模块 | 说明 |
|------|------|
| 双维评估 | Match + Recommend 解耦 |
| 深评 A–I | 强度、薪酬、僵尸岗、面试故事映射 |
| 用户裁定 | overrides 立法层 |
| 定稿排序 | 练手 → 冲刺策略 |

> Kit 化时：将 modes/脚本**模板化**，实例数据留用户私有目录。

### 3.4 后期·投递产出（v0.3 · M8–M9）

#### F4 · 简历生成（M8）

| 项 | 说明 |
|----|------|
| 用户故事 | 作为投递者，我希望按目标岗自动突出匹配证据、生成可审阅简历 |
| 输入 | profile + 深评 Block B + 航道模板 |
| 输出 | MD/HTML 简历（≤10 分钟人工可投递） |
| mode | [`modes/resume-gen.md`](modes/resume-gen.md) |

#### F4b · 作品集建议（M8+）

| 项 | 说明 |
|----|------|
| 用户故事 | 对照画像 gaps / JD 证据缺口，给出可执行的作品集补齐清单 |
| 输入 | profile + 目标岗或航道 |
| 输出 | 作品集建议 MD（优先级 · 证据类型 · 工期） |
| mode | [`modes/portfolio-advice.md`](modes/portfolio-advice.md) |

#### F5 · 面试话术 + 打招呼语（M9）

| 项 | 说明 |
|----|------|
| 用户故事 | 作为面试者，我希望每岗有 STAR 故事包；作为投递者，希望有开场打招呼语 |
| 输入 | story-bank + 深评 Block F + jobId |
| 输出 | 面试包 MD · 打招呼语短文案 |
| mode | [`modes/interview-pack.md`](modes/interview-pack.md) · [`modes/greeting.md`](modes/greeting.md) |

### 3.5 发布（v1.0 · M10）

- 仓库拆分：`career-transition-kit`（开源）+ 用户私有 workspace
- 一键启动：画像向导 + 工作台本地打开
- **AI 交付双通道**（见 [`docs/llm-workflow.md`](docs/llm-workflow.md)）：
  - **BYO-LLM（必要）**：`modes/*.md` + BYO-LLM 指南
  - **Cursor Skill（同发）**：`skill/career-transition/SKILL.md`

> 注意：本文「双通道获客」（M7）与「双通道 AI 交付」（modes vs Skill）是两层概念，勿混用。

### 3.6 AI 工作流架构

```
数据合约（JSON/YAML） + Python 确定性层     ← LLM 无关，开源核心
         ↑
modes/*.md 剧本（单一事实源）              ← 任意 LLM 粘贴执行
         ↑
skill/career-transition（Cursor 增强）     ← 与 Kit 一并交付，非硬依赖
```

| 阶段 | modes 剧本 | 执行者 | 用户动作 |
|------|-----------|--------|----------|
| 画像 | `profile-build.md` | 用户填 + LLM 辅助整理 | 确认后写 profile.json |
| 获客 B | `intake-search` · `intake-extract` | LLM + 公开页 | 确认后 import / 写 seed |
| Match | `match-eval.md` | LLM 起草 · 脚本规则分 | 确认 category / 分数 |
| Recommend | `recommend-deep.md` | LLM + 检索 | 确认 tier · intel |
| 深评 | `deep-eval.md` | LLM | 确认后写 deep 报告 |
| 简历/作品集/面试/招呼 | `resume-gen` · `portfolio-advice` · `interview-pack` · `greeting` | LLM | 审阅后定稿 |

---

## 4. 非功能需求

| 类别 | 要求 |
|------|------|
| 隐私 | 默认本地；禁止内置未授权爬虫；通道 A 仅用户已打开页前端抽取 |
| 可复现 | 脚本链 + verify 门禁 |
| 人机分工 | 阶段门禁；用户 overrides 不可被脚本静默覆盖 |
| 合规 | 开源仓库无真实公司投递策略、无招聘账号信息、无真实 jobs-seed |
| **LLM 无关（必要）** | 评估/深评/简历/面试的核心逻辑须在 `modes/` + `rubric` + 脚本中 |
| **Skill 同发** | 交付 `skill/career-transition/`，内容与 `modes/` 同源引用 |

---

## 5. 不在范围（v1.0 前）

- 云端 SaaS / 多用户账号
- 未授权登录爬取 / 官方私有 API 刷库
- 自动代投简历
- 与 job-search-plan 个人数据混仓
- 首版覆盖「国内一切」求职平台（首波四站，其余用 extractor 追加）

---

## 6. 里程碑映射

见 [`PRODUCT-ROADMAP.md`](PRODUCT-ROADMAP.md) · [`PLAN.md`](PLAN.md)

---

## 7. 关联文档

- 架构：[`docs/architecture.md`](docs/architecture.md)
- 职位契约：[`docs/job-schema.md`](docs/job-schema.md)
- 获客指南：[`docs/intake-guide.md`](docs/intake-guide.md)
- 评估框架：[`docs/evaluation-framework.md`](docs/evaluation-framework.md)
- **LLM 双通道交付**：[`docs/llm-workflow.md`](docs/llm-workflow.md)
- 数据分层：[`docs/data-layers.md`](docs/data-layers.md)
- 迁移清单：[`docs/MIGRATION.md`](docs/MIGRATION.md)
- 跨项目引用：[`REFERENCES.md`](REFERENCES.md)
