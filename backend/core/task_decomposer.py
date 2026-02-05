"""任务拆解器"""
from typing import List, Dict, Optional


class TaskDecomposer:
    """任务拆解器，将复杂任务拆解为子任务"""
    
    TASK_TEMPLATES = {
        "diabetes_followup": [
            {"id": "blood_sugar_assessment", "name": "血糖控制评估", "skill": "skill-hba1c-target", "requires_skill": True},
            {"id": "medication_compliance", "name": "用药依从性核查", "skill": None, "requires_skill": False},
            {"id": "complication_screening", "name": "并发症风险筛查", "skill": "skill-egfr-calc", "requires_skill": True},
            {"id": "cardiovascular_risk", "name": "心血管风险评估", "skill": "skill-ascvd-score", "requires_skill": True},
            {"id": "lifestyle_assessment", "name": "生活方式评估", "skill": None, "requires_skill": False},
            {"id": "recommendation_generation", "name": "随访建议生成", "skill": None, "requires_skill": False}
        ],
        "hypertension_followup": [
            {"id": "bp_assessment", "name": "血压控制评估", "skill": None, "requires_skill": False},
            {"id": "cardiovascular_risk", "name": "心血管风险评估", "skill": "skill-ascvd-score", "requires_skill": True},
            {"id": "medication_review", "name": "用药审查", "skill": "skill-drug-check", "requires_skill": True}
        ]
    }
    
    def decompose(self, task_type: str, patient_data: Optional[Dict] = None) -> List[Dict]:
        """
        拆解任务
        
        Args:
            task_type: 任务类型（如"diabetes_followup"）
            patient_data: 患者数据（可选）
        
        Returns:
            子任务列表
        """
        if task_type not in self.TASK_TEMPLATES:
            # 默认任务拆解
            return [
                {"id": "general_assessment", "name": "一般评估", "skill": None, "requires_skill": False}
            ]
        
        subtasks = self.TASK_TEMPLATES[task_type].copy()
        
        # 根据患者数据调整子任务
        if patient_data:
            # 如果没有肾功能数据，可能需要添加检查
            if "creatinine" not in patient_data.get("lab_results", {}):
                # 可以添加肾功能检查任务
                pass
        
        return subtasks
    
    def detect_task_type(self, query: str) -> str:
        """从查询中检测任务类型"""
        query_lower = query.lower()
        
        if "糖尿病" in query_lower or "diabetes" in query_lower or "血糖" in query_lower:
            return "diabetes_followup"
        elif "高血压" in query_lower or "hypertension" in query_lower or "血压" in query_lower:
            return "hypertension_followup"
        else:
            return "general"
