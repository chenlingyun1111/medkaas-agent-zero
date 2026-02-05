"""知识库API"""
from fastapi import APIRouter
from typing import List, Dict
from ..models.schemas import KnowledgeItem

router = APIRouter()

# 预设知识条目
KNOWLEDGE_BASE = [
    {
        "id": "cds-2024",
        "title": "《中国2型糖尿病防治指南(2024)》",
        "type": "guideline",
        "description": "中华医学会糖尿病学分会发布的最新版糖尿病防治指南，涵盖诊断标准、血糖控制目标、降糖药物选择、并发症筛查等核心内容。",
        "source": "中华医学会糖尿病学分会",
        "update_date": "2024-03-15",
        "citation_count": 1234
    },
    {
        "id": "hypertension-2024",
        "title": "《中国高血压防治指南(2024)》",
        "type": "guideline",
        "description": "国家心血管病中心发布的高血压防治指南，包括血压分级、目标值设定、降压药物选择原则和联合用药方案。",
        "source": "国家心血管病中心",
        "update_date": "2024-02-20",
        "citation_count": 856
    },
    {
        "id": "kdigo-ckd",
        "title": "KDIGO慢性肾脏病分期标准",
        "type": "standard",
        "description": "改善全球肾脏病预后组织（KDIGO）发布的CKD分期标准，基于eGFR和尿蛋白水平进行分期，指导糖尿病肾病等慢性肾脏病的诊断和管理。",
        "source": "KDIGO",
        "update_date": "2024-12-01",
        "citation_count": 567
    },
    {
        "id": "snomed-ct",
        "title": "SNOMED CT术语映射",
        "type": "terminology",
        "description": "标准化的医学术语编码系统，支持语义互操作，包括糖尿病、高血压等慢性病的标准编码。",
        "source": "SNOMED International",
        "update_date": "2024-12-01",
        "citation_count": 234
    }
]


@router.get("/", response_model=List[KnowledgeItem])
async def list_knowledge():
    """获取知识条目列表"""
    return KNOWLEDGE_BASE


@router.get("/{knowledge_id}", response_model=KnowledgeItem)
async def get_knowledge(knowledge_id: str):
    """获取知识详情"""
    for item in KNOWLEDGE_BASE:
        if item["id"] == knowledge_id:
            return item
    raise ValueError(f"Knowledge {knowledge_id} not found")


@router.post("/search")
async def search_knowledge(query: str, limit: int = 10):
    """搜索知识（RAG模拟）"""
    # 简单的关键词匹配模拟
    results = []
    query_lower = query.lower()
    
    for item in KNOWLEDGE_BASE:
        if query_lower in item["title"].lower() or \
           query_lower in item.get("description", "").lower():
            results.append({
                **item,
                "relevance_score": 0.9  # 模拟相关性分数
            })
    
    return {"results": results[:limit]}
