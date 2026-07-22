# LLM 工作流 · 双通道交付

> **原则**：任意大模型可用是 **必要条件**；Cursor Skill 是 **推荐增强**，与 Kit 一并发布。  
> **单一事实源**：`modes/*.md` 剧本 · 不绑定 Cursor 专有 API。

---

## 1. 设计目标

| 目标 | 说明 |
|------|------|
| **LLM 无关** | 用户可用 ChatGPT、Claude、Gemini、本地模型等完成评估/深评/简历/面试包 |
| **Cursor 增强** | 将已验证的 Cursor 工作流打包为 Skill，降低 IDE 用户上手成本 |
| **同源剧本** | Skill 与 BYO-LLM 指南引用同一份 `modes/`，避免双份维护 |
| **用户立法** | 无论哪种 LLM，最终分与裁定由用户确认后写入 JSON |

---

## 2. 三层运行时

```
┌─────────────────────────────────────────────────────────────┐
│  Layer 1 · 数据合约（LLM 无关）                              │
│  profile.json · jobs-seed.json · user-overrides.json        │
│  rubric.template.yaml · schemas/                            │
├─────────────────────────────────────────────────────────────┤
│  Layer 2 · 确定性逻辑（LLM 无关）                            │
│  Python：verify · rescore · init_workspace · search · 工作台  │
├─────────────────────────────────────────────────────────────┤
│  Layer 3 · 认知执行（可换 LLM）                              │
│  modes/*.md 剧本 → 用户自选 LLM 或 Cursor Skill 加载        │
└─────────────────────────────────────────────────────────────┘
```

**禁止**：将评分逻辑、门禁规则、数据写回仅写在 Cursor Rule/Skill 内而不落到 `modes/` 或脚本。

---

## 3. 双通道交付

### 通道 A · BYO-LLM（必要条件）

用户按 `docs/llm-workflow.md` + `modes/` 操作：

1. 初始化 workspace：`python scripts/init_workspace.py`
2. 建立画像：向导或手填 → `profile.json`（schema 校验）
3. 导入 JD：boss-jd-batch-tool → inbox → `jobs-seed.json`
4. 打开 `modes/match-eval.md`，将 **profile + JD + rubric** 粘贴到任意 LLM
5. 审阅 AI 起草的分项分 → 确认后写回 `jobs-seed.json`（或 `run_eval.py --apply`）
6. 重复 `modes/recommend-deep.md` · `modes/deep-eval.md` 等阶段剧本
7. 用户 override：`user-overrides.json` 立法层

**验收（M10）**：未安装 Cursor 的用户，仅凭 README + modes + Python，可完成 10 条样本 JD 双维评估。

### 通道 B · Cursor Skill（推荐增强 · 与 Kit 同发）

路径：`skill/career-transition/SKILL.md`（M10 从 `modes/` 同步生成或引用）

| 能力 | 说明 |
|------|------|
| 会话口令 | `评估本批` · `深评 job-xxx` · `生成简历` · `面试包` |
| 自动读档 | profile · rubric · jobs-seed · overrides · story-bank |
| Subagent | 批量 Match/Recommend · 并行深评（与 job-search-plan 验证一致） |
| 写回门禁 | 须用户确认或显式 `--apply`；遵守 DATA_CONTRACT |

Skill **不得**包含 Kit 核心逻辑的唯一副本；须 `See modes/match-eval.md` 式引用。

---

## 4. modes 剧本清单（M6 迁移自 job-search-plan）

| 文件 | Phase | 产出 |
|------|-------|------|
| `modes/profile-build.md` | 准入 | 引导填写 → profile.json 草稿 |
| `modes/match-eval.md` | 1 Match | match 分项 · gap · category 建议 |
| `modes/recommend-deep.md` | 2 Recommend | recommend 分 · intel/*.md |
| `modes/deep-eval.md` | 2 深评 | A–I 深报告 |
| `modes/finalize.md` | 3 定稿 | 练手/冲刺排序草案 |
| `modes/resume-gen.md` | 8 简历 | 岗定制简历 MD |
| `modes/interview-pack.md` | 9 面试 | STAR 故事包 |

每份 mode 头部统一：

```markdown
## 前置输入
- 读取：{文件列表}
## 禁止
- 未读 user-overrides 不得改 category/track
## 输出格式
- {JSON 字段或 Markdown 块}
## 用户确认
- 起草后暂停，等人确认再写回
```

---

## 5. 人机分工（两种通道一致）

| 角色 | 谁 | 做什么 |
|------|-----|--------|
| 立法者 | **用户** | 画像事实 · overrides · 策略门禁 · humanOverride |
| 分析师 | **LLM**（任意） | 按 rubric + modes 起草分项分、深评、文案 |
| 执法者 | **Python** | 规则分（城市 tier、薪资档）· verify · 工作台生成 |
| 编排者 | **Cursor Skill**（可选） | 自动读档、批处理、Subagent 并行 |

---

## 6. M10 发布清单

- [ ] `modes/` 全套剧本（与 job-search-plan 对齐、脱敏）
- [ ] `skill/career-transition/SKILL.md` 引用 modes，附口令表
- [ ] `docs/llm-workflow.md`（本文）+ README「无 Cursor 快速开始」
- [ ] 样本 walkthrough：`docs/examples/byo-llm-walkthrough.md`（10 JD 端到端）
- [ ] CI/脚本：`verify_modes_sync.py`（Skill 引用的 mode 路径存在）

---

## 7. 反模式

- ❌ 仅提供 Cursor Skill，无 modes 纯文本剧本
- ❌ 评分维度只写在 Skill prompt 里，未入 rubric.yaml
- ❌ LLM 直接改 jobs-seed 不经用户确认
- ❌ Skill 与 modes 内容分叉、双份维护

---

## 关联

- 评估框架：[`evaluation-framework.md`](evaluation-framework.md)
- 数据分层：[`data-layers.md`](data-layers.md)
- Pipeline：[`pipeline-stages.md`](pipeline-stages.md)
- 架构：[`architecture.md`](architecture.md)
