"""技能库管理器"""
from datetime import datetime
from typing import Dict, List, Optional
from .skills import hba1c_target, egfr_calc, ascvd_score, drug_check


class SkillLibrary:
    """技能库管理器，负责注册和执行所有临床技能"""
    
    def __init__(self):
        self.skills = {
            "skill-hba1c-target": hba1c_target.calculate_hba1c_target,
            "skill-egfr-calc": egfr_calc.calculate_egfr,
            "skill-ascvd-score": ascvd_score.calculate_ascvd,
            "skill-drug-check": drug_check.check_interactions
        }
        self.call_logs: List[Dict] = []
    
    def execute(self, skill_id: str, params: Dict) -> Dict:
        """
        执行指定技能
        
        Args:
            skill_id: 技能ID
            params: 技能参数
        
        Returns:
            技能执行结果
        """
        if skill_id not in self.skills:
            raise ValueError(f"未知技能ID: {skill_id}")
        
        # 执行技能
        result = self.skills[skill_id](**params)
        
        # 记录调用日志
        self.call_logs.append({
            "skill_id": skill_id,
            "params": params,
            "result": result,
            "timestamp": datetime.now().isoformat()
        })
        
        return result
    
    def get_skill_info(self, skill_id: str) -> Dict:
        """获取技能信息"""
        if skill_id not in self.skills:
            return None
        
        return {
            "skill_id": skill_id,
            "function": self.skills[skill_id].__name__,
            "doc": self.skills[skill_id].__doc__
        }
    
    def list_skills(self) -> List[str]:
        """列出所有可用技能ID"""
        return list(self.skills.keys())
    
    def get_call_logs(self, skill_id: Optional[str] = None) -> List[Dict]:
        """获取调用日志"""
        if skill_id:
            return [log for log in self.call_logs if log["skill_id"] == skill_id]
        return self.call_logs
