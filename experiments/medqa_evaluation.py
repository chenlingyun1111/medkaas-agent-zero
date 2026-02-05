"""MedQA评估数据生成"""
import json
from pathlib import Path
from backend.config import EXPERIMENT_RESULTS_DIR


def generate_medqa_questions(n: int = 50):
    """生成MedQA呼吸科测试题"""
    # 模拟MedQA题目（实际应该从MedQA数据集下载）
    questions = []
    
    # 呼吸系统相关题目模板
    topics = [
        "肺炎", "COPD", "哮喘", "肺栓塞", "肺结核", "肺癌", 
        "间质性肺病", "胸腔积液", "气胸", "呼吸衰竭"
    ]
    
    for i in range(n):
        topic = topics[i % len(topics)]
        question = {
            "id": f"MEDQA-RESP-{i+1:03d}",
            "question": f"关于{topic}的诊断和治疗，以下哪项是正确的？",
            "options": [
                f"选项A：{topic}的典型表现是...",
                f"选项B：{topic}的首选治疗是...",
                f"选项C：{topic}的并发症包括...",
                f"选项D：{topic}的预后因素有..."
            ],
            "correct_answer": "A" if i % 4 == 0 else "B" if i % 4 == 1 else "C" if i % 4 == 2 else "D",
            "topic": topic,
            "difficulty": "medium"
        }
        questions.append(question)
    
    # 保存
    output_file = EXPERIMENT_RESULTS_DIR / "medqa_respiratory_50.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)
    
    print(f"已生成{len(questions)}道MedQA题目，保存至: {output_file}")
    return questions


if __name__ == "__main__":
    questions = generate_medqa_questions(50)
    print(f"生成完成！题目数量: {len(questions)}")
