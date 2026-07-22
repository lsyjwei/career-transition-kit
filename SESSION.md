# 转行全流程向导 · Agent 会话

> **Glass 会话名**：`转行全流程向导`  
> **工作区**：本试验田仓库根目录（`08-coding试验田`）  
> **项目路径**：`projects/career-transition-guide/`

## 架构

```
1 Glass 会话 + 1 项目 Rule + 1 项目 Skill + 按需 Subagent
```

| 层 | 资产 |
|----|------|
| 会话 | **转行全流程向导** |
| Rule | `.cursor/rules/career-transition-guide-ops.mdc`（**须勾选**） |
| Skill | `.cursor/skills/career-transition-guide/SKILL.md` |
| 编排 | `@subproject-lead`（实现里程碑）· `@project-director`（看板） |

## 怎么用

1. Glass Home → 新建或打开 **「转行全流程向导」** 会话  
2. 工作区选 `08-coding试验田`，Rules 勾选 `career-transition-guide-ops.mdc`  
3. 首条消息示例：

```
会话启动：读取 projects/career-transition-guide/PRD.md 和 PLAN.md，汇报当前里程碑与下一步。
```

## 职责分工

| 谁 | 负责 |
|----|------|
| **job-search-plan 会话（用户约定·主运维线）** | **职位库更新、Match/Recommend/深评、定稿、工作台** |
| **boss-jd-batch-tool** | JD 采集扩展（已 GitHub 发布） |
| **本会话** | PRD/路线图、模板与向导、Kit 文档、M5–M10 实现编排 |
| **小红书会话** | 对外内容（素材来自 publish/） |
| **project-director** | PROJECTS.md 看板 |

> 职位库日常迭代**不在本会话** — 回 job-search-plan 相关会话处理。

## 口令

| 口令 | 动作 |
|------|------|
| `会话启动` | 读 PRD + PLAN + STATUS，汇报进度 |
| `推进 M5` | 画像模板 + schema + 向导（Profile Builder） |
| `推进 M6` | rubric 模板化 + 样本校准 |
| `推进 M7` | 职位检索 + 与 boss-jd-batch-tool 一体化设计 |
| `推进 M8` | 简历生成模块 |
| `推进 M9` | 面试话术包 |
| `更新 PRD` | 同步需求变更到 PRD.md + ROADMAP |
| `迁移检查` | 对照 docs/MIGRATION.md 核对文档完整性 |
| `开源边界检查` | 对照 docs/data-layers.md，确认无私有数据泄漏 |
| `LLM 工作流` | 读 docs/llm-workflow.md · 汇报双通道交付与 modes 清单 |
| `试用说明` | 打开 `试用使用说明.md` · 指导用户新开会话试用 |
| `试用通过，可以发布` | 仅当用户明确说出后：进入 `@github-publish` 准备 |

## 目录

| 路径 | 用途 |
|------|------|
| `PRD.md` | 产品需求（单一事实源） |
| `PRODUCT-ROADMAP.md` | 版本与里程碑 |
| `PLAN.md` / `STATUS.md` | 执行与进度 |
| `docs/` | 可开源框架文档 |
| `templates/` | profile / rubric 模板（M5+） |
| `publish/` | 对外案例资产 |

## 事件驱动

| 事件 | 动作 |
|------|------|
| job-search-plan 新 Phase ship | 更新 REFERENCES + ROADMAP「现状」列 |
| M5–M9 里程碑完成 | 更新 STATUS · PLAN · PROJECTS.md |
| M10 开源发布 | 拆仓库 `career-transition-kit` + README 一键上手 |

## 隐私红线

- **禁止**将 `job-search-plan` 的 profile / jobs-seed / overrides / 深评 / 简历复制到本项目
- 仅迁移**框架文档、脱敏案例、PRD、路线图**
- 样本数据须脱敏后方可进入 `templates/` 或 `docs/examples/`
