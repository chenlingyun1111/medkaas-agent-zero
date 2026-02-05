"""内循环执行引擎"""
from typing import Dict, List, Optional
from .skill_library import SkillLibrary
from .task_decomposer import TaskDecomposer


class InnerLoopEngine:
    """内循环执行引擎，负责任务拆解、技能调用、知识检索和建议生成"""
    
    def __init__(self, skill_library: SkillLibrary, knowledge_base=None, experience_base=None):
        self.skill_library = skill_library
        self.knowledge_base = knowledge_base
        self.experience_base = experience_base
        self.task_decomposer = TaskDecomposer()
    
    def execute(self, patient_data: Dict, task: str) -> Dict:
        """
        执行任务
        
        Args:
            patient_data: 患者数据
            task: 任务描述
        
        Returns:
            执行结果
        """
        # 1. 任务拆解
        task_type = self.task_decomposer.detect_task_type(task)
        subtasks = self.task_decomposer.decompose(task_type, patient_data)
        
        # 2. 执行每个子任务
        results = []
        skills_invoked = []
        knowledge_retrieved = []
        experience_matched = None
        
        for subtask in subtasks:
            subtask_result = {
                "subtask_id": subtask["id"],
                "subtask_name": subtask["name"],
                "status": "completed"
            }
            
            # 2.1 检索相关知识
            if self.knowledge_base:
                knowledge = self._search_knowledge(subtask["name"])
                if knowledge:
                    knowledge_retrieved.extend(knowledge)
                    subtask_result["knowledge"] = knowledge
            
            # 2.2 检索相关经验
            if self.experience_base:
                experience = self._search_experience(subtask["name"], patient_data)
                if experience and not experience_matched:
                    experience_matched = experience
            
            # 2.3 调用技能（如需要）
            skill_result = None
            if subtask.get("requires_skill") and subtask.get("skill"):
                skill_id = subtask["skill"]
                skill_params = self._extract_skill_params(skill_id, patient_data)
                
                if skill_params:
                    try:
                        skill_result = self.skill_library.execute(skill_id, skill_params)
                        skills_invoked.append({
                            "skill_id": skill_id,
                            "input": skill_params,
                            "output": skill_result
                        })
                        subtask_result["skill_result"] = skill_result
                    except Exception as e:
                        subtask_result["skill_error"] = str(e)
                        subtask_result["status"] = "error"
            
            # 2.4 生成建议（带证据绑定）
            recommendation = self._generate_recommendation(
                subtask, knowledge_retrieved, experience_matched, skill_result
            )
            subtask_result["recommendation"] = recommendation
            
            results.append(subtask_result)
        
        # 3. 汇总结果
        return {
            "task_type": task_type,
            "subtasks": results,
            "skills_invoked": skills_invoked,
            "knowledge_retrieved": knowledge_retrieved,
            "experience_matched": experience_matched,
            "summary": self._generate_summary(results)
        }
    
    def _search_knowledge(self, query: str) -> List[Dict]:
        """搜索知识（模拟）"""
        # 这里应该调用知识库API
        return [
            {"source": "CDS Guide 2024 §3.2", "content": f"关于{query}的指南内容..."}
        ]
    
    def _search_experience(self, query: str, patient_data: Dict) -> Optional[Dict]:
        """搜索经验（模拟）"""
        # 这里应该调用经验基API
        return {
            "id": "exp-001",
            "similarity": 0.88,
            "title": "相关经验案例"
        }
    
    def _extract_skill_params(self, skill_id: str, patient_data: Dict) -> Optional[Dict]:
        """从患者数据中提取技能参数"""
        params = {}
        
        if skill_id == "skill-hba1c-target":
            params = {
                "age": patient_data.get("age", 0),
                "duration": patient_data.get("diabetes_duration", 0),
                "has_cvd": patient_data.get("has_cvd", False),
                "has_hypoglycemia_history": patient_data.get("has_hypoglycemia_history", False),
                "life_expectancy": patient_data.get("life_expectancy", "long")
            }
        elif skill_id == "skill-egfr-calc":
            lab_results = patient_data.get("lab_results", {})
            params = {
                "creatinine": lab_results.get("creatinine", 0),
                "age": patient_data.get("age", 0),
                "gender": patient_data.get("gender", "male"),
                "race": patient_data.get("race", "asian")
            }
        elif skill_id == "skill-ascvd-score":
            lab_results = patient_data.get("lab_results", {})
            vital_signs = patient_data.get("vital_signs", {})
            params = {
                "age": patient_data.get("age", 0),
                "gender": patient_data.get("gender", "male"),
                "total_cholesterol": lab_results.get("total_cholesterol", 0),
                "hdl_cholesterol": lab_results.get("hdl_cholesterol", 0),
                "systolic_bp": vital_signs.get("systolic_bp", 0),
                "is_diabetic": "type_2_diabetes" in patient_data.get("diagnoses", []),
                "is_smoker": patient_data.get("is_smoker", False),
                "on_bp_treatment": len(patient_data.get("medications", [])) > 0
            }
        elif skill_id == "skill-drug-check":
            params = {
                "current_medications": patient_data.get("medications", []),
                "egfr": patient_data.get("egfr")
            }
        
        # 检查参数是否完整
        if all(v is not None and v != 0 for v in params.values() if isinstance(v, (int, float))):
            return params
        
        return None
    
    def _generate_recommendation(
        self,
        subtask: Dict,
        knowledge: List[Dict],
        experience: Optional[Dict],
        skill_result: Optional[Dict]
    ) -> str:
        """生成建议"""
        recommendation = f"基于{subtask['name']}的结果："
        
        if skill_result:
            recommendation += f" {skill_result.get('recommendation', '')}"
        
        if knowledge:
            recommendation += f" 依据：{knowledge[0]['source']}"
        
        if experience:
            recommendation += f" 参考相似案例（相似度{experience.get('similarity', 0):.0%}）"
        
        return recommendation
    
    def _generate_summary(self, results: List[Dict]) -> str:
        """生成汇总"""
        completed = sum(1 for r in results if r["status"] == "completed")
        total = len(results)
        return f"已完成{completed}/{total}个子任务"
