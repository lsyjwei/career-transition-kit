# PRD — Career Transition Kit（转行全流程向导）

> **版本**：0.2-draft · **维护**：转行全流程向导会话  
> **单一事实源**：需求变更先改本文，再同步 ROADMAP / PLAN

---

## 1. 产品概述

### 1.1 问题

转行求职者在 100+ JD 场景下面临：决策疲劳、工具断裂（采集/评估/投递分散）、「想去」≠「该去」的双维冲突。现有表格或一次性 AI 总结无法追溯、无法复用。

### 1.2 解决方案

**Career Transition Kit** — 本地可跑的转行决策工具包：

```
画像建立 → 职位检索入库 → 双维评估 → 深评 → 定稿策略 → 投递工作台 → 简历 → 面试包
```

### 1.3 目标用户

| 用户 | 场景 |
|------|------|
| **Primary** | 在职转行者（有明确目标航道，需系统化投递） |
| **Secondary** | Vibe Coding 学习者（希望 Fork 一套可复现工作流） |

### 1.4 验证依据

v0.1 已在 [`job-search-plan`](../job-search-plan) 个人实例验证：150+ 岗入库、全量深评、投递工作台交付（见 `publish/` 案例）。

---

## 2. 产品目标

| 目标 | 指标 |
|------|------|
| 他人可用 | Fork 后 **30 分钟**跑通画像 → 评估 → 入库 → 首屏工作台 |
| 决策可追溯 | 每岗结论可追溯到 rubric / 深评 / 用户裁定 |
| 隐私默认本地 | 用户数据不出本机；开源仅框架+脱敏样本 |
| 零运维 MVP | 无数据库；静态 HTML + Python 脚本 |
| **LLM 无关** | 核心流程不依赖 Cursor；任意大模型 + `modes/` 剧本可完成评估链 |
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

#### F3 · 职位检索（M7）

| 项 | 说明 |
|----|------|
| 用户故事 | 作为使用者，我希望采集 JD 后能检索、筛选、展开查看 |
| 输入 | boss-jd-batch-tool 导出 JSON → inbox 导入 |
| 输出 | 工作台筛选 UI + CLI `search_jobs.py` |
| 验收 | 20 条 JD 导入后可按分数/城市/关键词检索 |

### 3.2 中期·决策（v0.1 已验证 · 实例在 job-search-plan）

| 模块 | 说明 |
|------|------|
| 双维评估 | Match + Recommend 解耦 |
| 深评 A–I | 强度、薪酬、僵尸岗、面试故事映射 |
| 用户裁定 | overrides 立法层 |
| 定稿排序 | 练手 → 冲刺策略 |
| 投递工作台 | Tab + 全 JD + 外链 + 本地已投递标记 |

> Kit 化时：将 modes/脚本**模板化**，实例数据留用户私有目录。

### 3.3 后期·投递（v0.3）

#### F4 · 简历生成（M8）

| 项 | 说明 |
|----|------|
| 用户故事 | 作为投递者，我希望按目标岗自动突出匹配证据、生成可审阅简历 |
| 输入 | profile + 深评 Block B + 航道模板 |
| 输出 | MD/HTML 简历（≤10 分钟人工可投递） |

#### F5 · 面试话术（M9）

| 项 | 说明 |
|----|------|
| 用户故事 | 作为面试者，我希望每岗有 STAR 故事包、追问与反问清单 |
| 输入 | story-bank + 深评 Block F + jobId |
| 输出 | 面试包 MD/PDF |

### 3.4 发布（v1.0 · M10）

- 仓库拆分：`career-transition-kit`（开源）+ 用户私有 workspace
- 一键启动：画像向导 + 工作台本地服务
- **双通道 AI 交付**（见 [`docs/llm-workflow.md`](docs/llm-workflow.md)）：
  - **通道 A（必要）**：`modes/*.md` 纯文本剧本 + BYO-LLM 指南 · 无 Cursor 可跑通样本评估
  - **通道 B（同发）**：`skill/career-transition/SKILL.md` · 打包 Cursor 已验证工作流（读档、口令、Subagent）

### 3.5 AI 工作流架构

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
| Match | `match-eval.md` | LLM 起草 · 脚本规则分 | 确认 category / 分数 |
| Recommend | `recommend-deep.md` | LLM + 检索 | 确认 tier · intel |
| 深评 | `deep-eval.md` | LLM | 确认后写 deep 报告 |
| 简历/面试 | `resume-gen.md` · `interview-pack.md` | LLM | 审阅后定稿 |

---

## 4. 非功能需求

| 类别 | 要求 |
|------|------|
| 隐私 | 默认本地；禁止内置爬虫；仅用户主动浏览采集 JD |
| 可复现 | 脚本链 + verify 门禁 |
| 人机分工 | 阶段门禁；用户 overrides 不可被脚本静默覆盖 |
| 合规 | 开源仓库无真实公司投递策略、无 BOSS 账号信息 |
| **LLM 无关（必要）** | 评估/深评/简历/面试的核心逻辑须在 `modes/` + `rubric` + 脚本中；不得仅存在于 Cursor 专有配置 |
| **Skill 同发** | M10 交付 `skill/career-transition/`，内容与 `modes/` 同源引用，附口令与读档约定 |

---

## 5. 不在范围（v1.0 前）

- 云端 SaaS / 多用户账号
- 招聘平台爬虫
- 自动代投简历
- 与 job-search-plan 个人数据混仓

---

## 6. 里程碑映射

见 [`PRODUCT-ROADMAP.md`](PRODUCT-ROADMAP.md) · [`PLAN.md`](PLAN.md)

---

## 7. 关联文档

- 架构：[`docs/architecture.md`](docs/architecture.md)
- 评估框架：[`docs/evaluation-framework.md`](docs/evaluation-framework.md)
- **LLM 双通道**：[`docs/llm-workflow.md`](docs/llm-workflow.md)
- 数据分层：[`docs/data-layers.md`](docs/data-layers.md)
- 迁移清单：[`docs/MIGRATION.md`](docs/MIGRATION.md)
- 跨项目引用：[`REFERENCES.md`](REFERENCES.md)
