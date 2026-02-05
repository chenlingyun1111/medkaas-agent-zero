"""数据模型定义"""
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class AgentInfo(BaseModel):
    """Agent信息模型"""
    id: str
    name: str
    role: str
    status: str


class SkillExecuteRequest(BaseModel):
    """技能执行请求"""
    params: Dict[str, Any]


class SkillExecuteResponse(BaseModel):
    """技能执行响应"""
    skill_id: str
    result: Dict[str, Any]
    timestamp: str


class KnowledgeItem(BaseModel):
    """知识条目"""
    id: str
    title: str
    type: str
    description: Optional[str] = None
    source: Optional[str] = None
    update_date: Optional[str] = None
    citation_count: Optional[int] = 0


class ExperienceItem(BaseModel):
    """经验条目"""
    id: str
    type: str  # "success" / "failure" / "learning"
    title: str
    description: str
    key_decisions: List[str]
    lessons: List[str]
    skills_used: List[str]
    similarity_score: Optional[float] = None
    timestamp: str


class ChatMessage(BaseModel):
    """聊天消息"""
    message: str
    patient_id: Optional[str] = None


class ChatResponse(BaseModel):
    """聊天响应"""
    message: str
    task_decomposition: List[str]
    skills_invoked: List[Dict[str, Any]]
    knowledge_retrieved: List[Dict[str, Any]]
    experience_matched: Optional[Dict[str, Any]] = None
    evidence_bindings: List[Dict[str, Any]]
