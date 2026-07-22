# templates/

| 文件 | 状态 | 说明 |
|------|------|------|
| `profile.template.json` | M5 | 空白占位模板 |
| `profile.schema.json` | M5 | JSON Schema 校验 |
| `rubric.template.yaml` | M6 | Match / Recommend 可配置权重 · cityTier / salaryBands |
| `job.schema.json` | M7a | 职位契约（八元组 + platform + applyStatus） |
| `story-bank.template.md` | 待 M9 | 面试故事库 |

校验画像：`python scripts/validate_profile.py docs/examples/sample-profile.json`  
规则评估：`python scripts/run_eval.py`  
导入 batch：`python scripts/import_jobs.py -i docs/examples/sample-batch-import.json --dry-run`  
职位字段说明：[`../docs/job-schema.md`](../docs/job-schema.md)
