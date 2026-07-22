# BYO-LLM Walkthrough · 10 分钟 Match 走读

> 用 **虚构样例** 走一遍 Match，不依赖真实职位库。  
> 详细剧本：[`modes/match-eval.md`](../../modes/match-eval.md)

---

## 前置（约 2 分钟）

1. 读一眼样例画像：`docs/examples/sample-profile.json`
2. 打开样例职位：`docs/examples/sample-jobs.json`，先盯住 **`demo-001`**（ExampleCo · AI 应用产品经理）
3. （可选）跑规则分：

```bash
python scripts/run_eval.py \
  --profile docs/examples/sample-profile.json \
  --jobs docs/examples/sample-jobs.json
```

把输出里 `demo-001` 的 `locationRemoteSalary` 记下来，后面 LLM 优先采用规则分。

---

## 粘贴给 LLM 的步骤摘要（约 5–7 分钟）

在 Cursor / Claude / ChatGPT 新建对话，粘贴：

```
你是 Career Transition Kit 的 Match 评估助手。

请严格按 modes/match-eval.md 执行：
- 输入：我粘贴的 profile + 单条 JD（demo-001）
- 使用 rubric 的 match 权重与 matchBands（高≥75 / 中 50–74 / 低<50）
- 禁止编造 profile 中不存在的证据
- 若我提供了规则脚本的 locationRemoteSalary，优先采用
- 输出一条 JSON（字段见 match-eval.md）后暂停，等我确认再写回

下面是 profile：
（粘贴 sample-profile.json）

下面是 JD demo-001：
（粘贴该条 jobs 对象）

（可选）规则分 locationRemoteSalary = …
```

核对 LLM 输出是否含：

- `match` 六维分项 + `note`
- `matchTotal` · `matchBand`
- `gaps` 列表
- 可选 `categorySuggestion` · `llmRequired`

---

## 人确认（约 1 分钟）

- 分项是否「有证据」而不是空喊匹配
- `locationRemoteSalary` 与规则分若差 >15：以人裁定为准，记一句理由
- **不要**把结果写进任何真实职位库；试用阶段只看 JSON 草稿即可

---

## 下一步

- 批量：每批建议 ≤15 条，仍用虚构 `sample-jobs.json` 练手
- 深评：`modes/recommend-deep.md` / `modes/deep-eval.md`
- 本机私有区：`python scripts/init_workspace.py` 后再自备 JD
