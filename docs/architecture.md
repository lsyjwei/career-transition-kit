# 系统架构

> Career Transition Kit 目标架构（v1.0）

## 全景

```
┌─────────────────────────────────────────────────────────────┐
│                    Career Transition Kit                     │
├─────────────┬─────────────┬─────────────┬───────────────────┤
│  前期·准入   │  中期·决策   │  后期·投递   │  交付层            │
│  M5 画像    │  Match      │  M8 简历    │  工作台 HTML      │
│  M6 评估    │  Recommend  │  M9 面试包  │  本地 bat 启动    │
│  M7 检索    │  深评·定稿  │             │  Agent Skill      │
└─────────────┴─────────────┴─────────────┴───────────────────┘
         ↑                                              │
         │         boss-jd-batch-tool（采集）            │
         └──────────────────────────────────────────────┘
```

## 仓库拆分（M10 目标）

```
career-transition-kit/     # 开源
├── templates/             # profile · rubric · story-bank
├── schemas/
├── modes/                 # LLM 无关剧本（单一事实源）★
├── scripts/               # init · verify · run_eval · search
├── skill/                 # Cursor Skill（与 modes 同源，同发）★
│   └── career-transition/
│       └── SKILL.md
├── docs/
│   └── llm-workflow.md    # BYO-LLM + Skill 双通道说明
├── wizard/                # 画像向导
└── examples/              # 脱敏样本 · byo-llm-walkthrough

my-career-workspace/       # 用户私有（Fork 后本地）
├── profile.json
├── jobs-seed.json
├── user-overrides.json
├── reviews/
└── 投递状态/
```

## 会话架构（08-coding 试验田）

| Glass 会话 | 项目 | Rule |
|------------|------|------|
| job-search-plan 相关 | 个人 OS 运行 | job-search-plan-ops.mdc |
| **转行全流程向导** | Kit 产品化 | career-transition-guide-ops.mdc |
| 小红书内容运营策略 | 对外内容 | xiaohongshu-ops.mdc |

## 技术栈

- **数据**：JSON + YAML · 无 DB
- **逻辑**：Python 3 脚本链（LLM 无关）
- **UI**：静态 HTML/CSS/JS
- **AI · 必要**：`modes/*.md` 纯文本剧本 · 任意大模型可执行
- **AI · 增强**：`skill/career-transition/` Cursor Skill · 与 Kit 同发

## 设计原则

1. 双轴解耦：Match ≠ Recommend
2. 用户立法：overrides 与算法分离
3. 阶段门禁：Phase confirmed 才推进
4. 本地优先：隐私数据不出本机
5. **LLM 无关优先**：modes + 脚本是核心；Skill 引用 modes，不独占逻辑
6. **双通道同发**：无 Cursor 用户走 BYO-LLM；Cursor 用户走 Skill 降本
