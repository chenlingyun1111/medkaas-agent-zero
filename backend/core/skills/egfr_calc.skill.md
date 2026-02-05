# eGFR计算与CKD分期技能

## 技能ID
skill-egfr-calc

## 功能描述
基于CKD-EPI公式计算估算肾小球滤过率（eGFR），并根据KDIGO标准自动进行CKD分期。

## 适用场景
- 评估患者肾功能状态
- 判断药物（如二甲双胍）是否需要调整剂量
- 糖尿病肾病并发症筛查

## 输入参数

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| creatinine | float | 是 | 血清肌酐（μmol/L） |
| age | int | 是 | 患者年龄（岁） |
| gender | str | 是 | 性别："male"/"female" |
| race | str | 否 | 种族："asian"（默认） |

## 输出结果

| 字段 | 类型 | 说明 |
|------|------|------|
| egfr | float | eGFR值（ml/min/1.73m²） |
| ckd_stage | str | CKD分期（G1/G2/G3a/G3b/G4/G5） |
| recommendation | str | 临床建议 |

## CKD分期标准（KDIGO）

| 分期 | eGFR范围 | 肾功能描述 |
|------|----------|------------|
| G1 | ≥90 | 正常或升高 |
| G2 | 60-89 | 轻度下降 |
| G3a | 45-59 | 轻中度下降 |
| G3b | 30-44 | 中重度下降 |
| G4 | 15-29 | 重度下降 |
| G5 | <15 | 肾衰竭 |

## 药物剂量调整提示

| eGFR范围 | 二甲双胍建议 |
|----------|--------------|
| ≥45 | 正常剂量 |
| 30-44 | 减量至1000mg/d |
| <30 | 禁用 |

## 证据来源
- KDIGO 2024 Clinical Practice Guideline for CKD
- CKD-EPI Creatinine Equation (2021)
