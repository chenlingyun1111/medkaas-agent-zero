"""eGFR计算与CKD分期技能"""
from typing import Dict


def calculate_egfr(
    creatinine: float,
    age: int,
    gender: str,
    race: str = "asian"
) -> Dict:
    """
    基于CKD-EPI公式计算估算肾小球滤过率（eGFR），并根据KDIGO标准自动进行CKD分期。
    
    Args:
        creatinine: 血清肌酐（μmol/L）
        age: 患者年龄（岁）
        gender: 性别，"male"或"female"
        race: 种族，"asian"（默认）、"black"或"other"
    
    Returns:
        包含egfr、ckd_stage、recommendation的字典
    """
    # 转换单位: μmol/L -> mg/dL
    scr = creatinine / 88.4
    
    # CKD-EPI公式计算
    if gender == "female":
        if scr <= 0.7:
            egfr = 144 * (scr / 0.7) ** (-0.329) * (0.993 ** age)
        else:
            egfr = 144 * (scr / 0.7) ** (-1.209) * (0.993 ** age)
    else:  # male
        if scr <= 0.9:
            egfr = 141 * (scr / 0.9) ** (-0.411) * (0.993 ** age)
        else:
            egfr = 141 * (scr / 0.9) ** (-1.209) * (0.993 ** age)
    
    # 种族调整（亚洲人群通常不需要调整，但保留接口）
    if race == "black":
        egfr *= 1.159
    
    # CKD分期（KDIGO标准）
    if egfr >= 90:
        stage = "G1"
        recommendation = "肾功能正常，常规随访"
    elif egfr >= 60:
        stage = "G2"
        recommendation = "轻度下降，建议定期监测，控制危险因素"
    elif egfr >= 45:
        stage = "G3a"
        recommendation = "轻中度下降，加强监测，考虑转诊肾内科"
    elif egfr >= 30:
        stage = "G3b"
        recommendation = "中重度下降，肾内科随访，调整肾毒性药物"
    elif egfr >= 15:
        stage = "G4"
        recommendation = "重度下降，准备肾脏替代治疗"
    else:
        stage = "G5"
        recommendation = "肾衰竭，需透析或移植"
    
    return {
        "egfr": round(egfr, 1),
        "ckd_stage": stage,
        "recommendation": recommendation,
        "evidence": "KDIGO 2024 Clinical Practice Guideline for CKD"
    }
