"""药物相互作用检查技能"""
from typing import Dict, List, Optional


# 预设相互作用规则
INTERACTION_RULES = {
    ("metformin", "contrast_agent"): {
        "severity": "severe",
        "warning": "造影剂前后48h停用二甲双胍"
    },
    ("metformin", "egfr<30"): {
        "severity": "severe",
        "warning": "eGFR<30禁用二甲双胍"
    },
    ("metformin", "egfr<45"): {
        "severity": "moderate",
        "warning": "eGFR<45需减量"
    },
    ("acei", "arb"): {
        "severity": "severe",
        "warning": "ACEI与ARB不宜联用"
    },
    ("nsaid", "metformin"): {
        "severity": "moderate",
        "warning": "NSAIDs可能影响肾功能"
    },
    ("irbesartan", "hyperkalemia_risk"): {
        "severity": "moderate",
        "warning": "监测血钾水平"
    }
}


def check_interactions(
    current_medications: List[str],
    new_medication: Optional[str] = None,
    egfr: Optional[float] = None
) -> Dict:
    """
    检查患者当前用药与新增药物之间的相互作用，评估用药安全性。
    
    Args:
        current_medications: 当前用药列表
        new_medication: 拟新增药物（可选）
        egfr: 当前eGFR值，用于肾功能相关检查（可选）
    
    Returns:
        包含interactions、severity、warnings的字典
    """
    interactions = []
    warnings = []
    max_severity = "none"
    
    # 检查药物间相互作用
    all_medications = current_medications.copy()
    if new_medication:
        all_medications.append(new_medication)
    
    # 检查每对药物组合
    for i, med1 in enumerate(all_medications):
        for med2 in all_medications[i+1:]:
            # 标准化药物名称（转换为小写）
            med1_norm = med1.lower()
            med2_norm = med2.lower()
            
            # 检查预设规则
            for (drug1, drug2), rule in INTERACTION_RULES.items():
                if (drug1 in med1_norm and drug2 in med2_norm) or \
                   (drug2 in med1_norm and drug1 in med2_norm):
                    interactions.append({
                        "drug1": med1,
                        "drug2": med2,
                        "severity": rule["severity"],
                        "warning": rule["warning"]
                    })
                    warnings.append(f"{med1} + {med2}: {rule['warning']}")
                    
                    # 更新最高严重程度
                    severity_order = {"none": 0, "mild": 1, "moderate": 2, "severe": 3}
                    if severity_order[rule["severity"]] > severity_order[max_severity]:
                        max_severity = rule["severity"]
    
    # 检查肾功能相关限制
    if egfr is not None:
        for med in all_medications:
            med_norm = med.lower()
            if "metformin" in med_norm:
                if egfr < 30:
                    interactions.append({
                        "drug1": med,
                        "drug2": "肾功能",
                        "severity": "severe",
                        "warning": "eGFR<30禁用二甲双胍"
                    })
                    warnings.append(f"{med}: eGFR<30禁用二甲双胍")
                    max_severity = "severe"
                elif egfr < 45:
                    interactions.append({
                        "drug1": med,
                        "drug2": "肾功能",
                        "severity": "moderate",
                        "warning": "eGFR<45需减量"
                    })
                    warnings.append(f"{med}: eGFR<45需减量")
                    if max_severity == "none":
                        max_severity = "moderate"
    
    return {
        "interactions": interactions,
        "severity": max_severity,
        "warnings": warnings,
        "evidence": "DrugBank药物相互作用数据库、《中国2型糖尿病防治指南(2024)》"
    }
