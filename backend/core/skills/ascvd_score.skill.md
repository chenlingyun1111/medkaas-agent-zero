# 心血管风险ASCVD评分技能

## 技能ID
skill-ascvd-score

## 功能描述
基于Pooled Cohort Equations计算10年动脉粥样硬化性心血管疾病（ASCVD）风险，
用于指导一级预防决策。

## 适用场景
- 糖尿病患者心血管风险评估
- 高血压患者综合风险分层
- 他汀类药物启动决策
- 阿司匹林一级预防评估

## 输入参数

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| age | int | 是 | 年龄（40-79岁） |
| gender | str | 是 | 性别："male"/"female" |
| total_cholesterol | float | 是 | 总胆固醇（mmol/L） |
| hdl_cholesterol | float | 是 | HDL胆固醇（mmol/L） |
| systolic_bp | int | 是 | 收缩压（mmHg） |
| is_diabetic | bool | 是 | 是否有糖尿病 |
| is_smoker | bool | 是 | 是否吸烟 |
| on_bp_treatment | bool | 是 | 是否服用降压药 |

## 输出结果

| 字段 | 类型 | 说明 |
|------|------|------|
| risk_score | float | 10年ASCVD风险（%） |
| risk_level | str | 风险等级：low/moderate/high |
| recommendation | str | 治疗建议 |

## 风险分层标准

| 风险等级 | 10年风险 | 建议 |
|----------|----------|------|
| 低风险 | <5% | 生活方式干预 |
| 中风险 | 5-10% | 考虑他汀治疗 |
| 高风险 | >10% | 推荐他汀治疗 |

## 证据来源
- ACC/AHA 2019 Primary Prevention Guidelines
- Pooled Cohort Equations (2013)
