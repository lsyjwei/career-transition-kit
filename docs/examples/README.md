# docs/examples/

Kit 内置样例，用于向导演示与评估校准。

| 文件 | 用途 |
|------|------|
| [sample-profile.json](sample-profile.json) | 虚构/脱敏画像，校验 schema 与向导导出 |
| [sample-jobs.json](sample-jobs.json) | **完全虚构** JD（ExampleCo / DemoSoft / Contoso 等） |
| [sample-eval-output.json](sample-eval-output.json) | `run_eval.py` 默认输出（规则部分分） |
| [sample-batch-import.json](sample-batch-import.json) | 通道 A 统一 mid batch（多 platform）· import 自测 |
| [sample-workbench-jobs.json](sample-workbench-jobs.json) | 工作台演示用（含 applyStatus） |

## 硬规则

- 样例顶层 `meta.fictional: true` · `source: kit-demo-only`
- **不是**任何个人 `jobs-seed` 或真实投递库的子集
- 勿把用户私有职位库 / 投递工作台数据复制进本目录

校准：`python scripts/run_eval.py`  
导入自测：`python scripts/import_jobs.py -i docs/examples/sample-batch-import.json --dry-run`
