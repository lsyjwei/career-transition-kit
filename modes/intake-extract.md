# Mode · Intake Extract（通道 B · URL / 官网 / ATS 抽取）

> Career Transition Kit · 公开页字段抽取 · BYO-LLM 可粘贴执行  
> 契约：[`docs/job-schema.md`](../docs/job-schema.md)

## 前置输入

- 用户确认的公开 JD URL，**或**粘贴的公开 HTML/正文
- 可选：ATS 类型提示（Greenhouse / Lever / 飞书招聘页 / 官网 careers）
- 可选：`profile.json`（仅用于推断 `categoryHint`，不写回私有策略）

## 禁止

- 要求用户提供招聘站账号密码以代登
- 抽取付费墙 / 登录墙后的内容并声称「已合规公开」
- 未确认前 merge 进用户 `jobs-seed.json`
- 写入真实投递进度或个人备注到开源样例

## 步骤

1. 读取公开正文（用户粘贴优先；或总结用户提供的页面要点）
2. 映射到 Kit Job 字段（八元组 + 元数据）
3. 薪资解析为 `salaryK`（无法解析则 `null`）
4. `platform`：`public` 或 `ats`；`sourceType`：`public-url` / `public-ats`
5. 输出 JSON 草稿 → **人确认** → `import_jobs.py` 或手工并入 seed

## 输出格式

单个 Job 或小 batch：

```json
{
  "meta": {
    "source": "channel-b",
    "batchId": "public-YYYY-MM-DD"
  },
  "jobs": [
    {
      "id": "pub-...",
      "company": "",
      "title": "",
      "city": "",
      "salaryK": null,
      "remote": false,
      "requirements": [],
      "description": "",
      "sourceUrl": "https://...",
      "sourceType": "public-ats",
      "platform": "ats",
      "fetchedAt": "ISO8601"
    }
  ]
}
```

## 用户确认

- 核对公司名、职位名、城市、薪资是否与页面一致
- 确认后：

```bash
python scripts/import_jobs.py -i path/to/extracted.json -s workspace/jobs-seed.json
```

## 关联

- 搜候选链接：[`intake-search.md`](intake-search.md)
- 通道 A 手动采集：[`docs/intake-guide.md`](../docs/intake-guide.md)
