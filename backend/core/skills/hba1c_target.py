"""HbA1c目标评估技能"""
from typing import Dict


def calculate_hba1c_target(
    age: int,
    duration: int,
    has_cvd: bool,
    has_hypoglycemia_history: bool,
    life_expectancy: str = "long"
) -> Dict:
    """
    根据患者年龄、糖尿病病程、合并症情况等因素，基于《中国2型糖尿病防治指南(2024)》
    个性化评估HbA1c控制目标。
    
    Args:
        age: 患者年龄（岁）
        duration: 糖尿病病程（年）
        has_cvd: 是否合并心血管疾病
        has_hypoglycemia_history: 是否有低血糖史
        life_expectancy: 预期寿命，"long"（默认）或"limited"
    
    Returns:
        包含target、reasoning、evidence的字典
    """
    # 基于《中国2型糖尿病防治指南(2024)》
    evidence = "CDS Guide 2024 §3.2"
    
    if life_expectancy == "limited" or (age >= 75 and has_cvd):
        target = "<8.0%"
        reasoning = f"患者年龄{age}岁，预期寿命有限或合并严重并发症，建议放宽目标至<8.0%"
    elif age < 65 and duration < 10 and not has_cvd and not has_hypoglycemia_history:
        target = "<7.0%"
        reasoning = f"患者年龄{age}岁，病程{duration}年，无CVD，无低血糖史，建议严格控制至<7.0%"
    elif age >= 65 or has_cvd or has_hypoglycemia_history:
        target = "<7.5%"
        reasoning = f"患者年龄{age}岁，存在CVD或低血糖风险，建议目标<7.5%"
    else:
        target = "<7.5%"
        reasoning = f"患者年龄{age}岁，病程{duration}年，建议目标<7.5%"
    
    return {
        "target": target,
        "reasoning": reasoning,
        "evidence": evidence
    }
