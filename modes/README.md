# modes/

LLM 无关剧本目录（单一事实源）。任意大模型可打开对应 `.md`，粘贴 profile + JD + rubric 后执行。

## 索引

| 文件 | 用途 |
|------|------|
| [profile-build.md](profile-build.md) | 引导建立 / 补全 profile.json |
| [intake-search.md](intake-search.md) | 通道 B：口述/方向 → 公开岗候选链接 |
| [intake-extract.md](intake-extract.md) | 通道 B：URL/官网/ATS → Job 字段抽取 |
| [match-eval.md](match-eval.md) | Match 六维打分 |
| [recommend-deep.md](recommend-deep.md) | Recommend 六维 + 短 intel |
| [deep-eval.md](deep-eval.md) | 单岗深评 A–I |
| [finalize.md](finalize.md) | 冲刺 / 练手定稿草案 |
| [resume-gen.md](resume-gen.md) | 岗定制简历草稿 |
| [portfolio-advice.md](portfolio-advice.md) | 作品集补齐建议（对照 gaps） |
| [interview-pack.md](interview-pack.md) | STAR 面试话术包 |
| [greeting.md](greeting.md) | 投递打招呼语 / 开场短文案 |

## 产品闭环顺序（建议）

```
profile-build → intake-search/extract（或通道 A import）
  → match-eval → recommend-deep → deep-eval → finalize
  → 工作台 applyStatus → resume-gen / portfolio-advice / interview-pack / greeting
```

获客说明：[`docs/intake-guide.md`](../docs/intake-guide.md)  
本地工作台：[`wizard/workbench.html`](../wizard/workbench.html)

## BYO-LLM 用法

1. 打开本目录中对应 mode
2. 将「前置输入」所列文件内容粘贴给任意 LLM
3. 要求模型严格按「输出格式」起草
4. **等人确认**后再写入本地 JSON / reviews（遵守 mode 内「禁止」与「用户确认」）
5. 规则可算分可先跑：`python scripts/run_eval.py`（见 `docs/llm-workflow.md`）
6. 通道 A batch 导入：`python scripts/import_jobs.py -i docs/examples/sample-batch-import.json`

Cursor 用户可另用 `skill/career-transition/SKILL.md` 作增强编排；与 mode 冲突时 **以 mode 为准**。
