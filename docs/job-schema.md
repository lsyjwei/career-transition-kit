# 职位契约 · Job Schema

> Career Transition Kit · 评岗八元组 + 获客元数据 + 工作台扩展字段  
> JSON Schema：[`templates/job.schema.json`](../templates/job.schema.json)

---

## 1. 设计目标

- **评岗可读**：Match / Recommend / `run_eval.py` 所需字段齐全
- **双通道归一**：通道 A 扩展导出与通道 B AI 抽取 → 同一 `jobs-seed` 形状
- **可去重**：`platform` + `sourceUrl`（缺一则用规范化后的 `sourceUrl` 或稳定 `id`）
- **隐私**：开源仓只放虚构样例；用户 `applyStatus` 等进度字段仅存本地 workspace

---

## 2. 评岗必填（八元组核心）

| 字段 | 类型 | 说明 |
|------|------|------|
| `id` | string | Kit 内稳定 ID（导入时可生成 `imp-{platform}-{hash}`） |
| `company` | string | 公司名 |
| `title` | string | 职位名 |
| `city` | string | 城市或「远程」 |
| `salaryK` | number \| null | 月薪中位数（K）；解析失败可为 null |
| `remote` | boolean | 是否远程 |
| `requirements` | string[] | 任职要求要点（可从 JD 正文拆条） |
| `description` | string | JD 正文或摘要 |

可选评岗辅助：`categoryHint`（字符串，航道提示）。

---

## 3. 获客元数据

| 字段 | 类型 | 说明 |
|------|------|------|
| `sourceUrl` | string | 详情页 / 公开招聘页 URL |
| `sourceType` | string | 如 `manual-boss` · `manual-zhilian` · `public-ats` · `public-url` · `user-dictated` |
| `platform` | string | 手动站：`boss` · `zhilian` · `51job` · `liepin` · `other`；通道 B 可为 `public` / `ats` |
| `sourceBatch` | string | 导入批次号（可选） |
| `fetchedAt` | string | ISO8601 采集/拉取时间 |

---

## 4. 工作台扩展（本地可空）

| 字段 | 类型 | 说明 |
|------|------|------|
| `applyStatus` | string | `todo` · `applied` · `followup` · `rejected` · `offer` · `skip` |
| `appliedAt` | string \| null | 投递日期 ISO8601 |
| `notes` | string | 用户私有备注（**不进开源样例**） |

评估写回字段（由 Match/Recommend 流程写入，非 import 必填）：`match` · `recommend` · `category` · `track` 等，见评估框架文档。

---

## 5. jobs-seed 文件形状

```json
{
  "meta": {
    "version": "1.0.0",
    "source": "user-byo",
    "note": "用户自备；Kit 不提供真实职位库"
  },
  "jobs": [ /* Job objects */ ]
}
```

虚构演示样例：`docs/examples/sample-jobs.json`（`meta.fictional: true`）。

---

## 6. 通道 A · 统一 mid batch（扩展导出）

扩展仓导出（平台无关 mid schema），字段可用 snake_case；`import_jobs.py` 负责映射：

| mid 字段 | → Kit Job |
|----------|-----------|
| `platform` | `platform` · `sourceType: manual-{platform}` |
| `job_id` | 参与生成 `id`（若有） |
| `title` | `title` |
| `company` | `company` |
| `salary` | 解析 → `salaryK` |
| `jd_body` | `description`（并可拆 `requirements`） |
| `source_url` | `sourceUrl` |
| `location` | `city` · 推断 `remote` |
| `collected_at` | `fetchedAt` |

统一 batch 包装示例见 [`docs/examples/sample-batch-import.json`](examples/sample-batch-import.json)。

**去重键**：`(platform, sourceUrl)`；二者皆空时回退 `(company, title, city)` 弱键并告警。

---

## 7. 通道 B

公开页 / ATS / URL / 口述确认后的结构化结果，应写成同一 Job 对象，再经 `import_jobs.py` 或人工合并进 `jobs-seed`。`sourceType` 建议：`public-url` · `public-ats` · `user-dictated`。

---

## 8. 合规

- 禁止把真实个人 `jobs-seed`、投递记录写入开源仓
- 通道 A 仅用户已打开/已登录页的前端抽取与导出
- 通道 B 仅公开页；不做未授权登录爬取
