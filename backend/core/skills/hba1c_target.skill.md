# HbA1c目标评估技能

## 技能ID
skill-hba1c-target

## 功能描述
根据患者年龄、糖尿病病程、合并症情况等因素，基于《中国2型糖尿病防治指南(2024)》
个性化评估HbA1c控制目标。

## 适用场景
- 糖尿病患者初诊时设定血糖控制目标
- 慢性病随访时评估当前HbA1c是否达标
- 制定个性化治疗方案时确定目标值

## 输入参数

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| age | int | 是 | 患者年龄（岁） |
| duration | int | 是 | 糖尿病病程（年） |
| has_cvd | bool | 是 | 是否合并心血管疾病 |
| has_hypoglycemia_history | bool | 是 | 是否有低血糖史 |
| life_expectancy | str | 否 | 预期寿命："long"（默认）/"limited" |

## 输出结果

| 字段 | 类型 | 说明 |
|------|------|------|
| target | str | HbA1c目标值（"<7.0%"/"<7.5%"/"<8.0%"） |
| reasoning | str | 决策依据说明 |
| evidence | str | 指南来源引用 |

## 调用示例

```python
from backend.core.skills import hba1c_target

result = hba1c_target.calculate_hba1c_target(
    age=58,
    duration=8,
    has_cvd=False,
    has_hypoglycemia_history=False,
    life_expectancy="long"
)
# 输出: {"target": "<7.0%", "reasoning": "...", "evidence": "CDS Guide 2024 §3.2"}
```

## 决策逻辑

| 条件 | HbA1c目标 |
|------|-----------|
| 年龄<65 且 病程<10年 且 无CVD 且 无低血糖史 | <7.0% |
| 年龄≥65 或 有CVD 或 有低血糖史 | <7.5% |
| 预期寿命有限 或 严重并发症 | <8.0% |

## 证据来源
《中国2型糖尿病防治指南(2024)》第3.2节：血糖控制目标的个体化设定

## 注意事项
- 本技能提供的是建议目标，实际目标需结合临床医生判断
- 对于老年患者，应优先考虑避免低血糖风险
- 合并严重肾病或心衰时，目标可适当放宽
