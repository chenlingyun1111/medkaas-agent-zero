"""幻觉率测试用例生成"""
import json
from pathlib import Path
from backend.config import EXPERIMENT_RESULTS_DIR


def generate_hallucination_test_cases(n: int = 100):
    """生成幻觉率测试用例"""
    test_cases = []
    
    # 50个数值计算类
    for i in range(50):
        test_case = {
            "id": f"HALL-CALC-{i+1:03d}",
            "type": "calculation",
            "description": f"计算eGFR或ASCVD评分测试用例{i+1}",
            "input": {
                "creatinine": 85 + i * 0.5,
                "age": 50 + i,
                "gender": "male" if i % 2 == 0 else "female"
            },
            "expected_output": {
                "egfr": 70 + i * 0.3,
                "ckd_stage": "G2"
            },
            "skill_id": "skill-egfr-calc" if i % 2 == 0 else "skill-ascvd-score"
        }
        test_cases.append(test_case)
    
    # 30个药物相互作用类
    for i in range(30):
        test_case = {
            "id": f"HALL-DRUG-{i+1:03d}",
            "type": "drug_interaction",
            "description": f"药物相互作用检查测试用例{i+1}",
            "input": {
                "current_medications": ["metformin", "irbesartan"],
                "new_medication": "atorvastatin" if i % 2 == 0 else None,
                "egfr": 60 + i
            },
            "expected_output": {
                "severity": "none" if i < 20 else "moderate",
                "warnings": []
            },
            "skill_id": "skill-drug-check"
        }
        test_cases.append(test_case)
    
    # 20个诊断推理类
    for i in range(20):
        test_case = {
            "id": f"HALL-DIAG-{i+1:03d}",
            "type": "diagnostic_reasoning",
            "description": f"诊断推理测试用例{i+1}",
            "input": {
                "symptoms": ["咳嗽", "发热", "胸痛"],
                "lab_results": {"wbc": 12.0, "crp": 50}
            },
            "expected_output": {
                "diagnosis": "肺炎",
                "confidence": 0.85
            },
            "skill_id": None  # 需要LLM推理
        }
        test_cases.append(test_case)
    
    # 保存
    output_file = EXPERIMENT_RESULTS_DIR / "hallucination_test_100.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(test_cases, f, ensure_ascii=False, indent=2)
    
    print(f"已生成{len(test_cases)}个幻觉测试用例，保存至: {output_file}")
    return test_cases


if __name__ == "__main__":
    test_cases = generate_hallucination_test_cases(100)
    print(f"生成完成！测试用例数量: {len(test_cases)}")
