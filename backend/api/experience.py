"""经验基API"""
from fastapi import APIRouter
from typing import List, Dict, Optional
from datetime import datetime
from ..models.schemas import ExperienceItem
from pydantic import BaseModel

router = APIRouter()

# 预设经验条目
EXPERIENCE_BASE = [
    {
        "id": "exp-001",
        "type": "success",
        "title": "慢性病随访成功案例：HbA1c控制改善",
        "description": "通过个性化随访计划，结合HbA1c目标评估技能和用药调整建议，患者HbA1c从8.2%成功降至6.9%，达到控制目标。",
        "key_decisions": [
            "正确评估患者HbA1c目标（年龄58岁，无严重并发症 → 目标<7.0%）",
            "调用eGFR计算技能确认肾功能正常（eGFR 78 ml/min），可安全增加二甲双胍剂量",
            "基于指南推荐，加用DPP-4抑制剂，避免低血糖风险",
            "定期随访监测，及时调整方案"
        ],
        "lessons": [],
        "skills_used": ["skill-hba1c-target", "skill-egfr-calc"],
        "similarity_score": None,
        "timestamp": "2025-01-28T10:00:00"
    },
    {
        "id": "exp-002",
        "type": "failure",
        "title": "慢性病随访失败案例：未充分评估肾功能",
        "description": "在调整二甲双胍剂量时，未充分评估患者肾功能（eGFR 65 ml/min），建议将剂量从500mg bid增至1000mg bid。患者服药后出现恶心、乏力，复查eGFR降至58 ml/min，后经医生调整方案。",
        "key_decisions": [
            "调整二甲双胍剂量前未检查eGFR"
        ],
        "lessons": [
            "必须在调整二甲双胍剂量前检查eGFR，eGFR <60 ml/min时应减量或停用",
            "对于eGFR在60-90 ml/min之间的患者，应谨慎增加剂量，建议先增至750mg bid",
            "需要加强肾功能监测的频率，特别是调整用药后的1-2周内",
            "系统已更新：所有二甲双胍剂量调整建议必须绑定eGFR检查结果"
        ],
        "skills_used": ["skill-drug-check"],
        "similarity_score": None,
        "timestamp": "2025-01-15T14:30:00"
    },
    {
        "id": "exp-003",
        "type": "learning",
        "title": "HbA1c目标评估技能优化",
        "description": "基于500+慢性病随访数据验证，优化了HbA1c目标个性化推荐算法，准确率提升至96.8%，低血糖风险预测准确率提升至94.2%。",
        "key_decisions": [],
        "lessons": [
            "增加了年龄分层的权重调整（65-75岁患者目标放宽至<7.5%）",
            "整合了低血糖史、认知功能等因素，更精准评估低血糖风险",
            "优化了合并症（如CKD、心血管疾病）对目标值的影响权重",
            "增加了患者偏好和依从性的考虑因素"
        ],
        "skills_used": ["skill-hba1c-target"],
        "similarity_score": None,
        "timestamp": "2025-01-20T09:15:00"
    }
]


@router.get("/", response_model=List[ExperienceItem])
async def list_experience(experience_type: Optional[str] = None):
    """获取经验列表"""
    if experience_type:
        return [exp for exp in EXPERIENCE_BASE if exp["type"] == experience_type]
    return EXPERIENCE_BASE


@router.get("/{experience_id}", response_model=ExperienceItem)
async def get_experience(experience_id: str):
    """获取经验详情"""
    for item in EXPERIENCE_BASE:
        if item["id"] == experience_id:
            return item
    raise ValueError(f"Experience {experience_id} not found")


@router.post("/")
async def add_experience(experience: ExperienceItem):
    """添加新经验"""
    experience.timestamp = datetime.now().isoformat()
    EXPERIENCE_BASE.append(experience.dict())
    return {"id": experience.id, "status": "created"}


@router.post("/search")
async def search_experience(query: str, patient_data: Optional[Dict] = None, limit: int = 5):
    """搜索相似经验"""
    # 简单的相似度匹配模拟
    results = []
    query_lower = query.lower()
    
    for item in EXPERIENCE_BASE:
        score = 0.0
        if query_lower in item["title"].lower():
            score += 0.5
        if query_lower in item["description"].lower():
            score += 0.3
        
        # 如果提供了患者数据，可以计算更精确的相似度
        if patient_data:
            # 这里可以添加更复杂的相似度计算逻辑
            score += 0.2
        
        if score > 0:
            item_copy = item.copy()
            item_copy["similarity_score"] = min(score, 1.0)
            results.append(item_copy)
    
    # 按相似度排序
    results.sort(key=lambda x: x["similarity_score"], reverse=True)
    
    return {"results": results[:5]}
