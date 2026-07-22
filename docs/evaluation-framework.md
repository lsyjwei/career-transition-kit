# 双维评估框架

> 从 job-search-plan `evaluation/README.md` 抽象 · **通用、行业无关**  
> 个人 rubric 实例见 sibling · Kit 模板见 M6 `templates/rubric.template.yaml`

---

## 1. 两条评估轴

| 维度 | 问题 | 输出 |
|------|------|------|
| **匹配度 Match** | 这个职位和我有多 fit？ | 0–100 · 分项 · gap 清单 |
| **推荐度 Recommend** | 这个职位本身值不值得投？ | 0–100 · P0/P1/P2/Archive |

两条轴**解耦**：高匹配+低推荐、低匹配+高推荐都应能表达。

---

## 2. 匹配度 Match（100 分）

| 子维度 | 权重 | 定义 |
|--------|------|------|
| 能力重叠 | 25% | JD 核心要求 vs profile 证据重叠 |
| 证据就绪 | 20% | 作品/项目是否直接回应 JD |
| 经历可翻译 | 15% | 原行业经历映射目标职能 |
| 缺口可补齐 | 15% | 缺口严重度 × 补齐时间 |
| 转行门槛 | 10% | 学历/年限/隐性门槛 |
| 地点/远程/薪资 | 15% | 个人约束匹配 |

**档位**：高 ≥75 · 中 50–74 · 低 <50

---

## 3. 推荐度 Recommend（100 分）

| 子维度 | 权重 | 定义 |
|--------|------|------|
| 方向契合 | 25% | vs 目标航道权重 |
| 市场供给 | 20% | 同类岗位供给 |
| 公司与业务 | 20% | 阶段、清晰度、前景 |
| 成长与背书 | 15% | 履历杠杆 |
| 投递性价比 | 10% | 准备成本 vs 回报 |
| 薪酬性价比 | 10% | 该岗在市场中位置 |

**档位**：P0 ≥75 · P1 60–74 · P2 45–59 · Archive <45

---

## 4. 综合排序（可选）

几何均值：`√(Match × Recommend)` — 任一侧过低拉低优先级。

---

## 5. 人工 override

公式分是辅助。用户可保留 `humanOverride` 记录裁定理由。

---

## 6. 深评块（A–I）

深评在双维分之上补充：JD 逐条对照、薪酬调研、工作强度、僵尸岗风险、面试故事映射等。  
模板来源：job-search-plan `evaluation/templates/deep-report-template.md`

---

## 7. Kit 化要点（M6）

- [x] `rubric.template.yaml` 权重可配置（`templates/rubric.template.yaml` · v1.0.0-template）
- [x] 城市 tier / 薪资档可覆盖（占位 CityA/CityB；运行时优先 `profile.constraints.cityPriority`）
- [ ] 垂直扩展包（如 ai-pm.yaml）可选
- [x] 8–10 条样本校准流程（`docs/examples/sample-jobs.json` + `scripts/run_eval.py` + `modes/`）
