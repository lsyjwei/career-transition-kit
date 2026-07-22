# Mode · Intake Search（通道 B · 口述 / 方向搜岗）

> Career Transition Kit · 公开信息检索 · BYO-LLM 可粘贴执行  
> 合规：仅公开页与用户确认链接；禁止未授权登录爬取

## 前置输入

- `profile.json`（目标航道、城市、薪资、远程偏好）
- 用户口述：公司名 / 职位方向 / 关键词 / 排除项
- 可选：已有候选 URL 列表

## 禁止

- 调用或指导使用招聘平台**私有 API**、未授权账号爬取
- 在未获用户确认前写入 `jobs-seed.json`
- 编造「已投递」「内推通过」等虚假进度
- 把真实个人库或投递工作台数据复制进开源目录

## 步骤

1. 根据画像约束 + 口述，列出 **候选检索式**（中英文关键词、城市、职能）
2. 使用可用的公开检索（WebSearch / 用户粘贴的搜索结果），产出 **候选链接表**（每行一条）
3. 标注来源类型：`career-page` · `ats`（Greenhouse/Lever/飞书等）· `other-public`
4. **暂停**：等人勾选要拉取的 URL
5. 勾选后交给 [`intake-extract.md`](intake-extract.md) 或用户粘贴正文后抽取

## 输出格式

```markdown
# 公开岗候选 · {日期}

## 检索式
- ...

## 候选表（待确认）
| # | 公司 | 职位线索 | URL | 类型 | 备注 |
|---|------|----------|-----|------|------|
| 1 | ... | ... | https://... | ats | ... |

## 建议下一步
- 用户确认行号 → 执行 intake-extract
- 或导出为小 batch JSON 后：`python scripts/import_jobs.py -i ...`
```

## 用户确认

- 仅把**已确认**的条目进入抽取 / 导入
- `sourceType` 建议：`user-dictated`（口述发起）或后续抽取时改为 `public-url` / `public-ats`
