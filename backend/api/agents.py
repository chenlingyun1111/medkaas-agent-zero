"""Agent管理API"""
from fastapi import APIRouter
from typing import List
from ..models.schemas import AgentInfo

router = APIRouter()

# 预设Agent数据
AGENTS = [
    {"id": "supervisor", "name": "监督者Agent", "role": "任务拆解与分发", "status": "online"},
    {"id": "chronic-disease", "name": "慢性病管理Agent", "role": "糖尿病/高血压随访", "status": "online"},
    {"id": "medication-review", "name": "用药审查Agent", "role": "药物相互作用检查", "status": "online"},
    {"id": "clinical-reasoning", "name": "临床推理Agent", "role": "诊断推理与建议", "status": "online"},
    {"id": "literature-search", "name": "文献检索Agent", "role": "循证医学检索", "status": "online"},
    {"id": "nutrition", "name": "营养评估Agent", "role": "饮食与体重管理", "status": "online"}
]


@router.get("/", response_model=List[AgentInfo])
async def get_agents():
    """获取所有Agent列表"""
    return AGENTS


@router.get("/{agent_id}", response_model=AgentInfo)
async def get_agent(agent_id: str):
    """获取单个Agent详情"""
    for agent in AGENTS:
        if agent["id"] == agent_id:
            return agent
    raise ValueError(f"Agent {agent_id} not found")


@router.post("/{agent_id}/invoke")
async def invoke_agent(agent_id: str, query: dict):
    """调用Agent（模拟）"""
    # 这里只是模拟，实际会调用Agent编排器
    return {
        "agent_id": agent_id,
        "query": query,
        "response": "Agent响应（模拟）"
    }
