# Career Transition Kit · 转行全流程工具包

> **Status**: `v0.1.0` · public release  
> 行业无关的转行求职 OS：**本地画像 → 匹配评估 → 深评 / 定稿 → 简历与面试包**。  
> 你自备 LLM（Cursor / Claude / ChatGPT 等）与职位 JD；Kit 提供模板、向导、规则脚本与可粘贴 modes。

---

## 这是什么

| 你得到 | 你不得到 |
|--------|----------|
| 画像模板 + 浏览器向导 | 内置真实职位库 |
| Match / Recommend 量规与评估脚本 | 云端账号或数据上传 |
| BYO-LLM 剧本（`modes/`） | 替你投递、代写整份简历定稿 |
| Skill 口令与开源文档框架 | 作者个人求职数据 |

本仓库是 **可分发的 Kit**，不绑定任何人的职位库。职位与画像永远留在你本机。

---

## 隐私

- **本地优先**：画像、JD、评审写在你本机 `workspace/`（已 `.gitignore`）
- **不上传**：无强制联网 API；LLM 由你在自己的客户端粘贴使用
- **职位库自备（BYO-JD）**：`jobs-seed.json` 初始为空，请自行粘贴 JD
- 仓库样例仅为虚构：`docs/examples/`（`fictional: true`）

---

## 5 步快速开始

```bash
# 0. 进入本目录（克隆后）
cd career-transition-kit   # 或你的本地目录名

# 1. 初始化私有工作区（默认 ./workspace）
python scripts/init_workspace.py

# 2. 打开画像向导，导出覆盖 workspace/profile.json
#    wizard/profile-wizard.html  （浏览器打开即可）

# 3. 校验画像
python scripts/validate_profile.py workspace/profile.json

# 4. 用虚构样例跑通规则评估（推荐先于真实 JD）
python scripts/run_eval.py

# 5. 打开 modes/ 或 Skill，用你的 LLM 做 Match / 深评 / 简历 / 面试包
#    modes/README.md · skill/career-transition/SKILL.md
#    10 分钟 Match 走读: docs/examples/byo-llm-walkthrough.md
```

---

## 目录速览

| 路径 | 用途 |
|------|------|
| `wizard/` | 画像向导与预览（Daylight Studio UI） |
| `templates/` | profile / rubric 模板与 schema |
| `scripts/` | init_workspace · validate_profile · run_eval |
| `modes/` | BYO-LLM 可粘贴剧本 |
| `skill/career-transition/` | Cursor Skill |
| `docs/` | 架构、评估框架、数据分层、样例 |
| `workspace/` | **你的私有数据**（不入库） |

---

## License

MIT · Copyright (c) 2026 Career Transition Kit Contributors — 见 [`LICENSE`](LICENSE)
