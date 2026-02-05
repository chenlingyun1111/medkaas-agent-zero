"""Agent Hospital仿真环境"""
from typing import Dict, List
from .virtual_patient import VirtualPatientGenerator
from backend.core.agent_orchestrator import AgentOrchestrator


class AgentHospital:
    """Agent Hospital仿真环境"""
    
    def __init__(self, orchestrator: AgentOrchestrator = None):
        self.orchestrator = orchestrator or AgentOrchestrator()
        self.patient_generator = VirtualPatientGenerator()
        self.simulation_logs: List[Dict] = []
    
    def run_simulation(self, n_patients: int = 100) -> Dict:
        """
        运行仿真
        
        Args:
            n_patients: 患者数量
        
        Returns:
            仿真结果
        """
        patients = self.patient_generator.generate(n_patients)
        results = []
        
        for patient in patients:
            try:
                # 模拟诊疗流程
                consultation = self.orchestrator.process(
                    patient,
                    "进行慢性病随访评估"
                )
                
                # 评估结果
                evaluation = self.evaluate_consultation(patient, consultation)
                
                result = {
                    "patient_id": patient["id"],
                    "patient": patient,
                    "consultation": consultation,
                    "evaluation": evaluation,
                    "success": evaluation["success"]
                }
                
                results.append(result)
                self.simulation_logs.append(result)
                
            except Exception as e:
                # 记录错误
                results.append({
                    "patient_id": patient["id"],
                    "patient": patient,
                    "error": str(e),
                    "success": False
                })
        
        return self.summarize_results(results)
    
    def evaluate_consultation(self, patient: Dict, consultation: Dict) -> Dict:
        """评估诊疗结果"""
        # 简单的评估逻辑
        success = True
        issues = []
        
        # 检查是否有技能调用错误
        if not consultation.get("skills_invoked"):
            success = False
            issues.append("未调用任何技能")
        
        # 检查是否有建议生成
        if not consultation.get("recommendations"):
            success = False
            issues.append("未生成建议")
        
        return {
            "success": success,
            "issues": issues,
            "skills_count": len(consultation.get("skills_invoked", [])),
            "recommendations_count": len(consultation.get("recommendations", []))
        }
    
    def summarize_results(self, results: List[Dict]) -> Dict:
        """汇总结果"""
        total = len(results)
        successful = sum(1 for r in results if r.get("success", False))
        failed = total - successful
        
        # 统计技能调用
        total_skills = sum(len(r.get("consultation", {}).get("skills_invoked", [])) for r in results)
        
        return {
            "total_patients": total,
            "successful": successful,
            "failed": failed,
            "success_rate": successful / total if total > 0 else 0,
            "total_skills_invoked": total_skills,
            "results": results
        }
