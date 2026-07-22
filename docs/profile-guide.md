# Profile 字段说明

> M5 交付 · 对照 `templates/profile.schema.json`  
> 脱敏样例：[`examples/sample-profile.json`](examples/sample-profile.json)

---

## 1. 顶层结构

| 字段 | 必填 | 用途 |
|------|------|------|
| `meta` | 是 | 版本、主身份、目标航道 |
| `background` | 是 | 学历、工龄、原行业/岗位 |
| `govService` | 否 | 政府/公务项目背景扩展 |
| `evidence` | 是 | 可验证证据库（作品、文档、Demo） |
| `strengths` | 是 | 优势 bullet 列表 |
| `gaps` | 是 | 结构化缺口与补齐计划 |
| `constraints` | 是 | 在职状态、城市、薪资、投递窗口 |
| `experienceTranslation` | 是 | 原经历 → 目标职能映射词典 |

画像属于**用户私有层**（见 [`data-layers.md`](data-layers.md)），仅用户或向导确认后写入 `profile.json`。

---

## 2. meta — 元信息与航道

| 字段 | 类型 | 说明 |
|------|------|------|
| `version` | semver | 如 `1.0.0` |
| `updatedAt` | date | `YYYY-MM-DD` |
| `source` | string | 可选，画像来源备注 |
| `primaryIdentity` | string | 一句话主身份，简历/深评锚点 |
| `targetTracks` | object | 主/副/试探航道 |

### targetTracks.*（track 对象）

| 字段 | 说明 |
|------|------|
| `label` | 航道名称，如「AI 应用产品经理」 |
| `weight` | 0–1，三航道建议合计约 1 |
| `resume` | 对应简历文件名（M8 使用） |
| `note` | 投递策略备注 |

**下游消费**：M6 Recommend「方向契合」、岗位分类、M8 简历选型。

---

## 3. background — 硬背景

| 字段 | 说明 |
|------|------|
| `education` | 学历 |
| `yearsExperience` | 总工龄 |
| `govServiceYears` | 公务/政府项目年限（可选） |
| `industry` | 原行业 |
| `role` | 原岗位 |
| `age` | 年龄（可选） |
| `ielts` | 英语成绩（可选） |

**下游消费**：Match「转行门槛」、深评职级策略。

---

## 4. govService — 公务背景（可选）

整块可省略。适用于有政府项目、公务对接经历的用户。

| 字段 | 说明 |
|------|------|
| `years` | 服务年限 |
| `employerContext` | 单位类型 + 角色（脱敏表述） |
| `projectScope` | 项目性质 |
| `dailyWork` | 日常工作关键词数组 |

---

## 5. evidence — 证据库

动态对象：键为证据槽 id，值为 evidenceItem。

### evidenceItem 公共字段

| 字段 | 说明 |
|------|------|
| `status` | **必填** · `ready` \| `in-progress` \| `planned` |
| `project` | 项目/作品名 |
| `detail` | 技术栈、规模、链接说明 |
| `maturityTarget` | 成熟度目标 |
| `deliverables` | 交付物列表 |

### 预设槽位（可扩展）

| 槽位 | 典型用途 |
|------|----------|
| `writing` | 长篇/签约创作 |
| `demo` | 可演示作品 |
| `pmDocs` | PRD / 用户旅程等 |
| `portfolio` | 作品集站点 |

**下游消费**：Match「证据就绪」「能力重叠」。

---

## 6. strengths / gaps

### strengths

字符串数组，≥1 条。自由描述可验证优势。

### gaps

| 字段 | 说明 |
|------|------|
| `id` | camelCase slug，如 `noFormalPM` |
| `severity` | `high` \| `medium` \| `low` |
| `mitigation` | 补齐动作与证据计划 |
| `note` | 补充说明 |

**下游消费**：Match「缺口可补齐」、深评 gap 表、简历补强叙事。

---

## 7. constraints — 个人约束

| 字段 | 说明 |
|------|------|
| `employment` | 在职转行 / 裸辞等 |
| `weeklyHours` | 每周可投入小时 |
| `cityPriority` | 城市 tier 映射（T1–T5+） |
| `salaryTargetMinK` | 薪资底线（K/月） |
| `salaryPreferredMinK` | 期望下限（≥ 底线） |
| `applyWindow` | 批次投递日期区间 |
| `noApplyBeforeDemoL3` | 作品成熟度门禁 |

### cityPriority

与 M6 `rubric.template.yaml` 的 `locationSalary.cityTier` 对齐。未列入 tier 的城市在 Match 地点维度得 0 分。

---

## 8. experienceTranslation — 经历翻译

键值对：`原经历标签` → `目标职能表述`。

示例：

```json
{
  "项目负责人": "产品 Owner / 0-1 推进",
  "用户研究": "访谈、调研与需求归纳"
}
```

**下游消费**：Match「经历可翻译」、简历与面试话术。

---

## 9. 校验与向导

```bash
# 校验样例
python scripts/validate_profile.py docs/examples/sample-profile.json

# 校验用户 profile
python scripts/validate_profile.py /path/to/my-workspace/profile.json
```

画像向导：在浏览器打开 [`wizard/profile-wizard.html`](../wizard/profile-wizard.html)，五步填写后：

- **下载** `profile.json`
- **在线预览**：可读版画像结论页，支持 **保存为 PDF**（[`wizard/profile-preview.html`](../wizard/profile-preview.html)）

**隐私**：填写内容仅保存在本机浏览器，不上传云端或后台。他人试用见 [`wizard/README.md`](../wizard/README.md)。

---

## 10. 与 rubric 对齐检查清单

- [ ] `targetTracks.primary` 已填且 weight ≥ 0.4
- [ ] 至少一条 `evidence.*.status === "ready"`（或接受 wizard 警告）
- [ ] `cityPriority.T1` 非空
- [ ] `experienceTranslation` ≥ 2 对
- [ ] `gaps` 每条有 `mitigation`

---

## 关联

- Schema：[`../templates/profile.schema.json`](../templates/profile.schema.json)
- 空白模板：[`../templates/profile.template.json`](../templates/profile.template.json)
- 评估框架：[`evaluation-framework.md`](evaluation-framework.md)
