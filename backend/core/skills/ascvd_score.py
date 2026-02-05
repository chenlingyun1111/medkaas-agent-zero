"""心血管风险ASCVD评分技能"""
from typing import Dict
import math


def calculate_ascvd(
    age: int,
    gender: str,
    total_cholesterol: float,
    hdl_cholesterol: float,
    systolic_bp: int,
    is_diabetic: bool,
    is_smoker: bool,
    on_bp_treatment: bool
) -> Dict:
    """
    基于Pooled Cohort Equations计算10年动脉粥样硬化性心血管疾病（ASCVD）风险。
    
    Args:
        age: 年龄（40-79岁）
        gender: 性别，"male"或"female"
        total_cholesterol: 总胆固醇（mmol/L）
        hdl_cholesterol: HDL胆固醇（mmol/L）
        systolic_bp: 收缩压（mmHg）
        is_diabetic: 是否有糖尿病
        is_smoker: 是否吸烟
        on_bp_treatment: 是否服用降压药
    
    Returns:
        包含risk_score、risk_level、recommendation的字典
    """
    # 简化版ASCVD风险计算（基于Pooled Cohort Equations简化模型）
    # 注意：完整公式非常复杂，这里使用简化版本用于演示
    
    # 转换单位：mmol/L -> mg/dL
    tc_mgdl = total_cholesterol * 38.67
    hdl_mgdl = hdl_cholesterol * 38.67
    
    # 基础风险因子
    risk_factors = 0
    
    # 年龄因子
    if gender == "male":
        age_factor = math.log(age) * 12.344
    else:
        age_factor = math.log(age) * -29.799
    
    # 胆固醇因子
    tc_factor = math.log(tc_mgdl) * 11.853
    hdl_factor = math.log(hdl_mgdl) * -7.990
    
    # 血压因子
    if on_bp_treatment:
        bp_factor = math.log(systolic_bp) * 1.797
    else:
        bp_factor = math.log(systolic_bp) * 1.764
    
    # 其他因子
    smoker_factor = 7.837 if is_smoker else 0
    diabetes_factor = 0.658 if is_diabetic else 0
    
    # 计算风险（简化公式，实际Pooled Cohort Equations更复杂）
    if gender == "male":
        baseline = -61.18
        risk_score = baseline + age_factor + tc_factor + hdl_factor + bp_factor + smoker_factor + diabetes_factor
    else:
        baseline = -29.18
        risk_score = baseline + age_factor + tc_factor + hdl_factor + bp_factor + smoker_factor + diabetes_factor
    
    # 转换为百分比（使用sigmoid函数近似）
    import numpy as np
    risk_percent = 100 / (1 + np.exp(-risk_score / 10))
    
    # 风险分层
    if risk_percent < 5:
        risk_level = "low"
        recommendation = "低风险，建议生活方式干预"
    elif risk_percent < 10:
        risk_level = "moderate"
        recommendation = "中风险，考虑他汀治疗"
    else:
        risk_level = "high"
        recommendation = "高风险，推荐他汀治疗"
    
    return {
        "risk_score": round(risk_percent, 2),
        "risk_level": risk_level,
        "recommendation": recommendation,
        "evidence": "ACC/AHA 2019 Primary Prevention Guidelines"
    }
