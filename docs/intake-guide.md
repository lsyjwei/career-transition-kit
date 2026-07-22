# 获客指南 · Dual-Channel Intake

> 大量建 JD 库 → 归一 `workspace/jobs-seed.json` → 评估 / 工作台  
> 契约：[`job-schema.md`](job-schema.md) · 导入：`python scripts/import_jobs.py`

---

## 1. 双通道总览

| 通道 | 谁采集 | 产出 | Kit 动作 |
|------|--------|------|----------|
| **A · 多平台手动** | 用户在招聘站详情页点「收集」（扩展） | 统一 batch JSON（含 `platform`） | `import_jobs.py` merge |
| **B · AI 公开拉** | 用户口述 / 给 URL；AI 搜公开页或 ATS | 结构化 Job 草稿 | 人确认后 import 或手写 seed |

```
通道 A batch JSON ──┐
                     ├→ import_jobs.py → workspace/jobs-seed.json → 评估 / 工作台
通道 B 结构化 Job ──┘
```

**合规**：通道 A 仅已打开页前端抽取；通道 B 仅公开页。禁止未授权爬取与官方私有 API。

---

## 2. 通道 A · 多平台手动采集

### 2.1 平台（首波）

| platform 值 | 站点 |
|-------------|------|
| `boss` | BOSS 直聘 |
| `zhilian` | 智联招聘 |
| `51job` | 前程无忧 |
| `liepin` | 猎聘 |

扩展仓实现「壳 + 站点 extractor」；本 Kit **不**内置浏览器扩展。

### 2.2 推荐工作流

1. 安装多平台 JD 采集扩展（见 sibling / 总 Skill「安装采集扩展」）
2. 在详情页点「＋ 收集 JD」，批量导出 JSON 到本地 inbox
3. 导入：

```bash
python scripts/import_jobs.py \
  --input path/to/batch.json \
  --seed workspace/jobs-seed.json \
  --batch-id 2026-07-22-a
```

4. 去重键：`platform` + `sourceUrl`（已存在则跳过或 `--update` 刷新正文）
5. 导入后跑规则分或 BYO-LLM：`modes/match-eval.md`

### 2.3 mid → Kit 映射

见 [`job-schema.md`](job-schema.md) §6。`sourceType` 自动为 `manual-{platform}`。

虚构自测样例：[`examples/sample-batch-import.json`](examples/sample-batch-import.json)。

---

## 3. 通道 B · AI 公开拉取

| 场景 | Mode | 说明 |
|------|------|------|
| 口述公司/职位方向 | [`modes/intake-search.md`](../modes/intake-search.md) | 候选链接表 → **人确认** |
| 已有 URL / 官网 / ATS | [`modes/intake-extract.md`](../modes/intake-extract.md) | 字段抽取 → Job 草稿 |

可选：将公开 HTML 存 `workspace/inbox/raw/`（用户自备；Kit 可不提供 fetch 脚本）。抽取结果写成与通道 A 相同的 Job / 小 batch，再 `import_jobs.py`。

`sourceType` 建议：`public-url` · `public-ats` · `user-dictated`；`platform` 可用 `public` / `ats`。

---

## 4. 导入后

1. 打开 [`wizard/workbench.html`](../wizard/workbench.html)，加载 `jobs-seed` 或 demo JSON，筛选并标记 `applyStatus`
2. `评估本批` → Match / Recommend / 深评
3. 对 P0 岗：`简历` · `作品集建议` · `面试包` · `打招呼语`

---

## 5. 硬规则

- ❌ 真实个人 jobs-seed / 投递记录 **永不** 提交到开源仓
- ❌ 不要从「投递工作台」或 job-search-plan 复制私有库做演示
- ✅ 开源演示只用 `docs/examples/` 虚构数据
