"""MedKaaSAget-zero训练策略"""
from typing import Dict, List
from .agent_hospital import AgentHospital


class MedKaaSAgetZero:
    """MedKaaSAget-zero训练策略，通过自我博弈实现进化"""
    
    def __init__(self, agent_hospital: AgentHospital):
        self.hospital = agent_hospital
        self.experience_buffer: List[Dict] = []
    
    def train(self, iterations: int = 100) -> Dict:
        """
        训练Agent
        
        Args:
            iterations: 迭代次数
        
        Returns:
            训练结果和指标
        """
        for i in range(iterations):
            # 运行仿真（每次1名患者）
            result = self.hospital.run_simulation(n_patients=1)
            
            # 提取经验
            experience = self.extract_experience(result)
            if experience:
                self.experience_buffer.append(experience)
            
            # 优先采样失败案例
            if result.get("success_rate", 1.0) < 1.0:
                self.reflect_on_failure(result)
        
        return self.compute_metrics()
    
    def extract_experience(self, result: Dict) -> Dict:
        """从结果中提取经验"""
        if not result.get("results"):
            return None
        
        patient_result = result["results"][0]
        
        return {
            "patient_id": patient_result.get("patient_id"),
            "success": patient_result.get("success", False),
            "skills_used": [
                skill["skill_id"] 
                for skill in patient_result.get("consultation", {}).get("skills_invoked", [])
            ],
            "timestamp": patient_result.get("timestamp")
        }
    
    def reflect_on_failure(self, result: Dict):
        """反思失败案例"""
        # 这里可以添加更复杂的反思逻辑
        # 例如：分析失败原因，生成负向约束等
        pass
    
    def compute_metrics(self) -> Dict:
        """计算训练指标"""
        if not self.experience_buffer:
            return {"error": "No experience collected"}
        
        total = len(self.experience_buffer)
        successful = sum(1 for exp in self.experience_buffer if exp.get("success", False))
        
        # 统计技能使用频率
        skill_usage = {}
        for exp in self.experience_buffer:
            for skill in exp.get("skills_used", []):
                skill_usage[skill] = skill_usage.get(skill, 0) + 1
        
        return {
            "total_experiences": total,
            "successful_experiences": successful,
            "success_rate": successful / total if total > 0 else 0,
            "skill_usage": skill_usage,
            "experience_buffer_size": len(self.experience_buffer)
        }
