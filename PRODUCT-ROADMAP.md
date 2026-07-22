# 产品路线图 — Career Transition Kit

> **维护会话**：Glass「转行全流程向导」  
> **项目路径**：`projects/career-transition-guide/`  
> **个人实例**：[`../job-search-plan`](../job-search-plan)（v0.1 运行态）

---

## 1. 产品愿景

```
输入：我是谁（画像）+ 我想去哪（目标航道）+ 市场上有哪些岗（检索）
处理：双维评估 → 深评 → 定稿策略
输出：投什么（工作台）→ 怎么投（简历）→ 怎么聊（面试话术）
```

| 阶段 | 用户价值 | 现状 |
|------|----------|------|
| **前期·准入** | 5 分钟建立个人画像与评估体系 | **M5–M6 已交付**（虚构样本校准） |
| **前期·获客** | 从招聘平台检索并入库岗位 | boss-jd-batch-tool 已有 · M7 一体化 |
| **中期·决策** | 匹配/推荐/深评/定稿 | job-search-plan **已验证** |
| **后期·投递** | 简历生成 + 面试话术 | 待 M8–M9 |

---

## 2. 版本规划

### v0.1 — 个人 OS（job-search-plan · 2026-06）

见 sibling 项目。本会话**不重复维护**运行数据，仅引用验证结论。

### v0.2 — 可配置 Kit（本会话 M5–M7）

#### M5 · 个人画像建立

| 交付 | 路径 |
|------|------|
| profile.template.json | `templates/` |
| profile.schema.json | `templates/` |
| 画像向导 | `wizard/` 或静态 HTML |
| init_workspace.py | `scripts/` |
| profile-guide.md | `docs/` |

#### M6 · 能力评估体系

| 交付 | 路径 |
|------|------|
| rubric.template.yaml | `templates/` |
| **modes/** 全套剧本 | `modes/*.md`（LLM 无关 · 单一事实源） |
| calibrate_sample.py | `scripts/` |
| run_eval.py | `scripts/` |
| 脱敏样本 | `docs/examples/` |
| llm-workflow.md | `docs/`（BYO-LLM 指南） |

#### M7 · 职位检索

| 交付 | 说明 |
|------|------|
| search_jobs.py | CLI 检索 |
| 工作台筛选 spec | 设计文档 → job-search-plan 实现 |
| inbox 一体化指南 | `docs/intake-guide.md` |

### v0.3 — 投递闭环（M8–M9）

- M8 简历：`resume/templates/` · `profile-to-resume.py`
- M9 面试：`interview/story-bank.template.md` · `gen_interview_pack.py`

### v1.0 — 可发布产品（M10）

- 仓库 `career-transition-kit` 开源拆分
- 一键启动 + **双通道 AI 交付**：
  - **必要**：`modes/` + `docs/llm-workflow.md` · 无 Cursor 可跑通 10 条样本评估
  - **同发**：`skill/career-transition/SKILL.md` · Cursor 工作流打包（引用 modes，不独占逻辑）

---

## 3. 里程碑总表

| # | 里程碑 | 依赖 | 状态 |
|---|--------|------|------|
| M0 | 立项 + 文档迁移 | — | **completed** |
| M5 | 画像建立 | job-search-plan profile 结构 | **completed** |
| M6 | 评估体系模板化 | M5 | **completed** |
| M7 | 职位检索一体化 | M6 · boss-jd-batch-tool | planned |
| M8 | 简历生成 | job-search-plan 深评 | planned |
| M9 | 面试话术包 | M8 | planned |
| M10 | v1.0 打包发布 | M5–M9 | planned |

---

## 4. 实施顺序

```
M0 立项迁移 ✅
  → M5 画像模板化
  → M6 评估体系 + 校准
  → M7 检索 UI
  → M8 简历
  → M9 面试包
  → M10 开源
```

**原则**：本地可跑 · 零数据库 · Fork 可用 · 不上云 · **任意 LLM 可用（必要）** · Skill 与 Kit 同发

---

## 5. 关联文档

- PRD：[`PRD.md`](PRD.md)
- 执行：[`PLAN.md`](PLAN.md)
- 会话：[`SESSION.md`](SESSION.md)
- 引用：[`REFERENCES.md`](REFERENCES.md)

---

*维护：转行全流程向导会话*
