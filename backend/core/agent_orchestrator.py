"""Agent编排器"""
from typing import Dict, Optional
from .inner_loop import InnerLoopEngine
from .skill_library import SkillLibrary


class AgentOrchestrator:
    """Agent编排器，负责多Agent协作和任务分发"""
    
    def __init__(self):
        self.skill_library = SkillLibrary()
        self.inner_loop = InnerLoopEngine(
            skill_library=self.skill_library,
            knowledge_base=None,  # 可以注入知识库服务
            experience_base=None   # 可以注入经验基服务
        )
    
    def process(self, patient_data: Dict, query: str) -> Dict:
        """
        处理患者查询
        
        Args:
            patient_data: 患者数据
            query: 查询内容
        
        Returns:
            处理结果
        """
        # 1. 监督者分析任务
        # 这里可以添加更复杂的任务分析逻辑
        
        # 2. 执行内循环
        result = self.inner_loop.execute(patient_data, query)
        
        # 3. 汇总结果
        return {
            "query": query,
            "patient_id": patient_data.get("id"),
            "task_decomposition": [st["subtask_name"] for st in result["subtasks"]],
            "skills_invoked": result["skills_invoked"],
            "knowledge_retrieved": result["knowledge_retrieved"],
            "experience_matched": result["experience_matched"],
            "recommendations": [st["recommendation"] for st in result["subtasks"]],
            "summary": result["summary"]
        }
