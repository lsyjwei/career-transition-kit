# 产品路线图 — Career Transition Kit

> **维护会话**：Glass「转行全流程向导」  
> **项目路径**：`projects/career-transition-guide/`  
> **个人实例**：[`../job-search-plan`](../job-search-plan)（v0.1 运行态 · 数据不入本仓）

---

## 1. 产品愿景（北极星闭环）

```
输入：我是谁（画像）+ 我想去哪（航道）+ 市场上有哪些岗（双通道获客）
处理：Match / Recommend / 深评 / 定稿
输出：工作台进度 → 按岗简历 → 作品集建议 → 面试话术 + 打招呼语
```

| 阶段 | 用户价值 | 现状 |
|------|----------|------|
| **前期·准入** | 建立个人画像与评估体系 | **M5–M6 已交付**（虚构样本校准） |
| **前期·获客** | 多站手动 + AI 公开拉，归一 jobs-seed | **M7 = 双通道**（M7a/b/c） |
| **中期·决策** | 匹配/推荐/深评/定稿 | job-search-plan **已验证** · Kit modes 已有 |
| **后期·投递** | 简历 · 作品集建议 · 面试 · 打招呼 | **M8–M9**（modes 剧本先行） |

形态 **C**：Kit · 多平台采集扩展 · 总 Skill 包 **三仓并存**（扩展/总包另仓迭代）。

---

## 2. 版本规划

### v0.1 — 个人 OS（job-search-plan · 2026-06）

见 sibling 项目。本会话**不重复维护**运行数据，仅引用验证结论。

### v0.2 — 可配置 Kit（本会话 M5–M6 · 已交付）

#### M5 · 个人画像建立

| 交付 | 路径 |
|------|------|
| profile.template.json / schema | `templates/` |
| 画像向导 | `wizard/` |
| init_workspace.py | `scripts/` |
| profile-guide.md | `docs/` |

#### M6 · 能力评估体系

| 交付 | 路径 |
|------|------|
| rubric.template.yaml | `templates/` |
| modes/ 评估链剧本 | `modes/*.md` |
| run_eval.py | `scripts/` |
| 虚构样本 | `docs/examples/` |
| llm-workflow.md | `docs/` |

### v0.3 — 获客 + 投递闭环（M7–M9）

#### M7 · 双通道获客（本迭代核心）

| 子里程碑 | 交付 | 说明 |
|----------|------|------|
| **M7a** | job-schema · import_jobs.py · intake-guide | 统一 batch（含 `platform`）→ merge jobs-seed；去重 `sourceUrl`+`platform` |
| **M7b** | intake-search · intake-extract | 通道 B：口述/URL/官网/ATS |
| **M7c** | 工作台模板 | 本地 HTML：筛选 + `applyStatus`；仅虚构 demo |

**通道 A**：国内多平台手动采集（首波 BOSS / 智联 / 前程 / 猎聘）· 扩展仓实现，Kit 只收契约与 import。  
**通道 B**：公开页 / ATS / URL / 口述检索 · Kit modes。

#### M8 · 简历 + 作品集建议

- `modes/resume-gen.md`（已有）
- `modes/portfolio-advice.md`（对照 gaps 补齐清单）

#### M9 · 面试话术 + 打招呼语

- `modes/interview-pack.md`（已有 · STAR）
- `modes/greeting.md`（开场/招呼短文案）

### v1.0 — 可发布产品（M10）

- 仓库 `career-transition-kit` 开源拆分（lite 已发 v0.1.0）
- **AI 交付双通道**：modes（必要）+ `skill/career-transition/`（同发）

---

## 3. 里程碑总表

| # | 里程碑 | 依赖 | 状态 |
|---|--------|------|------|
| M0 | 立项 + 文档迁移 | — | **completed** |
| M5 | 画像建立 | job-search-plan profile 结构 | **completed** |
| M6 | 评估体系模板化 | M5 | **completed** |
| M7a | 契约 + import + intake-guide | M6 | **completed** |
| M7b | AI 公开拉取 modes | M7a | **completed** |
| M7c | 工作台模板 | M7a | **completed** |
| M8 | 简历 + 作品集建议 | 深评 / profile gaps | **completed**（modes） |
| M9 | 面试包 + 打招呼语 | M8 素材 | **completed**（modes） |
| M10 | v1.0 打包发布 | M5–M9 | **completed (lite · v0.1.0)** |

---

## 4. 实施顺序

```
M0 ✅ → M5 ✅ → M6 ✅ → M10-lite ✅
  → M7a 契约/import → M7b 通道B modes → M7c 工作台
  → M8 简历+作品集 → M9 面试+打招呼
  → 扩展仓多平台 / 总 Skill 包（另仓）→ 再发版
```

**原则**：本地可跑 · 零数据库 · Fork 可用 · 不上云 · 任意 LLM · 真实 JD 永不入开源仓

---

## 5. 关联文档

- PRD：[`PRD.md`](PRD.md)
- 执行：[`PLAN.md`](PLAN.md)
- 会话：[`SESSION.md`](SESSION.md)
- 引用：[`REFERENCES.md`](REFERENCES.md)
- 获客：[`docs/intake-guide.md`](docs/intake-guide.md)

---

*维护：转行全流程向导会话*
