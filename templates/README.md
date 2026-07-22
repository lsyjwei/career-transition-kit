# templates/

| 文件 | 状态 | 说明 |
|------|------|------|
| `profile.template.json` | M5 | 空白占位模板 |
| `profile.schema.json` | M5 | JSON Schema 校验 |
| `rubric.template.yaml` | M6 | Match / Recommend 可配置权重 · cityTier / salaryBands |
| `story-bank.template.md` | 待 M9 | 面试故事库 |

校验画像：`python scripts/validate_profile.py docs/examples/sample-profile.json`  
规则评估：`python scripts/run_eval.py`
