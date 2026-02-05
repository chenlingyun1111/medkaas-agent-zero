"""对话API"""
from fastapi import APIRouter
from typing import Dict, List
from ..models.schemas import ChatMessage, ChatResponse

router = APIRouter()


@router.post("/message", response_model=ChatResponse)
async def send_message(message: ChatMessage):
    """发送消息并获取回复"""
    # 这里是模拟响应，实际会调用Agent编排器
    # 根据消息内容，模拟任务拆解和技能调用
    
    # 模拟任务拆解
    task_decomposition = [
        "血糖控制评估",
        "用药依从性核查",
        "并发症风险筛查",
        "生活方式评估",
        "随访建议生成"
    ]
    
    # 模拟技能调用
    skills_invoked = []
    if "血糖" in message.message or "HbA1c" in message.message:
        skills_invoked.append({
            "skill_id": "skill-hba1c-target",
            "input": {"age": 58, "duration": 8, "has_cvd": False, "has_hypoglycemia_history": False},
            "output": {"target": "<7.0%", "evidence": "CDS Guide 2024 §3.2"}
        })
    
    if "肾功能" in message.message or "eGFR" in message.message:
        skills_invoked.append({
            "skill_id": "skill-egfr-calc",
            "input": {"creatinine": 85, "age": 58, "gender": "female"},
            "output": {"egfr": 72.0, "ckd_stage": "G2"}
        })
    
    # 模拟知识检索
    knowledge_retrieved = [
        {"source": "CDS Guide 2024 §3.2", "content": "血糖控制目标的个体化设定..."},
        {"source": "KDIGO CKD分期标准", "content": "eGFR 60-89 ml/min为G2期..."}
    ]
    
    # 模拟经验匹配
    experience_matched = {
        "id": "exp-001",
        "similarity": 0.88,
        "title": "慢性病随访成功案例：HbA1c控制改善"
    }
    
    # 模拟证据绑定
    evidence_bindings = [
        {"claim": "建议HbA1c目标<7.0%", "evidence": "CDS Guide 2024 §3.2"},
        {"claim": "eGFR 72 ml/min为G2期", "evidence": "KDIGO CKD分期标准"}
    ]
    
    # 生成回复消息
    ai_message = f"感谢您的描述。我已经分析了您的情况：\n"
    ai_message += f"- 已拆解为{len(task_decomposition)}个子任务\n"
    ai_message += f"- 调用了{len(skills_invoked)}个技能\n"
    ai_message += f"- 检索了{len(knowledge_retrieved)}份指南\n"
    ai_message += f"- 匹配到相似经验（相似度88%）\n\n"
    ai_message += "建议：根据当前HbA1c 7.5%，建议目标<7.0%。eGFR 72 ml/min（G2期），可继续使用二甲双胍。"
    
    return ChatResponse(
        message=ai_message,
        task_decomposition=task_decomposition,
        skills_invoked=skills_invoked,
        knowledge_retrieved=knowledge_retrieved,
        experience_matched=experience_matched,
        evidence_bindings=evidence_bindings
    )


@router.get("/history")
async def get_chat_history(patient_id: str, limit: int = 50):
    """获取对话历史"""
    # 模拟历史记录
    return {
        "patient_id": patient_id,
        "messages": [
            {
                "role": "user",
                "content": "最近血糖有点高",
                "timestamp": "2025-02-05T10:00:00"
            },
            {
                "role": "assistant",
                "content": "我理解您的担忧...",
                "timestamp": "2025-02-05T10:00:05"
            }
        ]
    }


@router.post("/follow-up")
async def follow_up_conversation(patient_id: str, query: str):
    """随访对话"""
    return {
        "patient_id": patient_id,
        "query": query,
        "response": "随访评估已完成，建议定期复查。"
    }
