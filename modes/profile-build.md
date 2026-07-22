# Mode · Profile Build（建立画像）

> Career Transition Kit · 行业无关 · BYO-LLM 可粘贴执行

## 前置输入

- 读取（若已有）：`profile.json` 或 `templates/profile.template.json`
- 参考：`templates/profile.schema.json` · `docs/profile-guide.md`
- 用户口述或笔记：背景、证据、优势、缺口、约束、经历翻译表

## 禁止

- 编造未由用户确认的工作经历、学历、作品链接
- 写入真实投递策略、具体公司名单、私有 overrides
- 跳过 schema 必填字段直接宣称「画像完成」
- 未读 `user-overrides.json`（若存在）时改写已裁定字段

## 输出格式

按 `profile.schema.json` 输出一份 **JSON 草稿**（可放在 Markdown 代码块中），至少包含：

```json
{
  "meta": { "version": "1.0.0", "updatedAt": "YYYY-MM-DD", "primaryIdentity": "", "targetTracks": {} },
  "background": {},
  "evidence": {},
  "strengths": [],
  "gaps": [],
  "constraints": { "cityPriority": {}, "salaryTargetMinK": 0, "salaryPreferredMinK": 0 },
  "experienceTranslation": {}
}
```

文末附 **待用户确认清单**（3–8 条）：缺口严重度、城市优先级、薪资底线、主航道权重是否属实。

## 用户确认

- 起草后 **暂停**；等人逐项确认后再写入 `profile.json`
- 建议确认后运行：`python scripts/validate_profile.py profile.json`
- 未确认前不得进入 Match / Recommend 批量评估
