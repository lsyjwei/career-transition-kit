# Mode · Match Eval（匹配度评估）

> Career Transition Kit · 行业无关 · BYO-LLM 可粘贴执行

## 前置输入

- `profile.json`（已校验）
- 本批 JD 列表（JSON 或逐条粘贴）：`id` · `company` · `title` · `city` · `salaryK` · `remote` · `requirements` · `description`
- `templates/rubric.template.yaml` 或用户 `rubric.yaml` 中的 **match** 权重与档位
- 可选：规则脚本预计算结果（`scripts/run_eval.py` 输出中的 `locationRemoteSalary`）

## 禁止

- 未读 `user-overrides.json` 不得改 `category` / `track`
- 不得用个人私有投递策略覆盖公式权重
- 不得编造 profile 中不存在的证据来抬高分
- 批量超过建议上限时勿一次硬评完（建议每批 ≤15）

## 输出格式

对每条 JD 输出 JSON 对象数组元素，字段：

```json
{
  "jobId": "",
  "match": {
    "capabilityOverlap": { "score": 0, "note": "" },
    "evidenceReady": { "score": 0, "note": "" },
    "experienceTranslation": { "score": 0, "note": "" },
    "gapFillable": { "score": 0, "note": "" },
    "transitionBarrier": { "score": 0, "note": "" },
    "locationRemoteSalary": { "score": 0, "note": "优先采用规则分若已提供" }
  },
  "matchTotal": 0,
  "matchBand": "high|mid|low",
  "gaps": ["..."],
  "categorySuggestion": "optional-string",
  "llmRequired": false
}
```

`matchTotal` = 各子维 `score * weight` 之和（0–100）。  
档位：高 ≥75 · 中 50–74 · 低 <50（以 rubric `matchBands` 为准）。

## 用户确认

- 起草后暂停；人确认分项与 `categorySuggestion` 后再写回职位库
- 规则可算的 `locationRemoteSalary` 若与 LLM 差 >15，以人裁定为准并记 `humanOverride` 理由
