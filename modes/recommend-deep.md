# Mode · Recommend Deep（推荐度评估）

> Career Transition Kit · 行业无关 · BYO-LLM 可粘贴执行

## 前置输入

- `profile.json`（尤其 `meta.targetTracks`、约束与缺口）
- 本批 JD（含 Match 结果更佳，但非强制）
- rubric 中 **recommend** 权重与 `recommendBands`
- 可选公开信息：公司阶段、岗位供给观感（勿粘贴用户私有 intel 库）

## 禁止

- 未读 `user-overrides.json` 不得改 `category` / `track`
- 不得写入具体真实公司「必投名单」或私有投递策略
- 不得将 Match 分直接当作 Recommend 分
- 不得编造无法核验的「内部消息」抬分

## 输出格式

对每条 JD：

```json
{
  "jobId": "",
  "recommend": {
    "directionFit": { "score": 0, "note": "" },
    "marketSupply": { "score": 0, "note": "" },
    "companyBusiness": { "score": 0, "note": "" },
    "growthEndorsement": { "score": 0, "note": "" },
    "applyROI": { "score": 0, "note": "" },
    "salaryROI": { "score": 0, "note": "" }
  },
  "recommendTotal": 0,
  "priorityBand": "P0|P1|P2|Archive",
  "intelBrief": "可选短 Markdown：业务一句话 + 风险点",
  "llmRequired": true
}
```

档位默认：P0 ≥75 · P1 60–74 · P2 45–59 · Archive <45。

可选附：`composite = sqrt(matchTotal * recommendTotal)`（若已有 Match）。

## 用户确认

- 起草后暂停；人确认 `priorityBand` 与 intel 摘要后再落盘
- 若人裁定与公式档不一致，写 `humanOverride`（理由必填）
