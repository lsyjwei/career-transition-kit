# Mode · Finalize（定稿排序）

> Career Transition Kit · 行业无关 · BYO-LLM 可粘贴执行

## 前置输入

- 本窗口职位列表：含 Match、Recommend、可选深评结论、`humanOverride`
- `profile.json` 约束（城市、薪资、时间窗口、证据就绪门槛）
- `user-overrides.json`（若存在）— **必须先读**
- rubric 档位定义

## 禁止

- 未读 overrides 不得改 `category` / `track`
- 不得用 AI「替用户决定」最终投递策略；只出 **草案**
- 不得引入 Kit 外私有公司名单或个人专属 bonus 规则（除非用户本轮明确粘贴）
- 不得在证据门槛未满足时，把岗直接标为「立即海投」而不标注风险

## 输出格式

Markdown + 可选 JSON：

```markdown
## 定稿草案（待确认）

### 冲刺清单（建议优先）
| 优先级 | jobId | 标题 | Match | Recommend | 一句话理由 |
|--------|-------|------|-------|-----------|------------|

### 练手 / 校准清单
| jobId | 目的 | 准备成本 |

### 观望 / Archive
| jobId | 原因 |

### 本窗口不做的事
- ...
```

可选机器可读：

```json
{
  "window": "YYYY-MM-DD",
  "sprint": [{ "jobId": "", "order": 1, "reason": "" }],
  "practice": [{ "jobId": "", "purpose": "" }],
  "holdOrArchive": [{ "jobId": "", "reason": "" }]
}
```

## 用户确认

- 草案必须等人裁定后才成为「本周/本窗执行清单」
- 裁定变更记入 overrides 或 `humanOverride`，勿静默改分
