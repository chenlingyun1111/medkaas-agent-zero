"""虚拟患者生成器"""
import random
from typing import List, Dict


class VirtualPatientGenerator:
    """虚拟患者生成器"""
    
    # 常见中文姓名
    FIRST_NAMES = ["王", "李", "张", "刘", "陈", "杨", "赵", "黄", "周", "吴"]
    LAST_NAMES = ["芳", "伟", "敏", "静", "丽", "强", "磊", "军", "洋", "勇", "艳", "杰", "娟", "涛", "明", "超", "秀", "霞", "平", "刚"]
    
    def random_name(self) -> str:
        """生成随机中文姓名"""
        return random.choice(self.FIRST_NAMES) + random.choice(self.LAST_NAMES)
    
    def generate_diagnoses(self) -> List[str]:
        """生成诊断"""
        base = ["type_2_diabetes"]
        if random.random() < 0.6:
            base.append("hypertension")
        if random.random() < 0.3:
            base.append("dyslipidemia")
        return base
    
    def generate_lab_results(self, age: int, gender: str) -> Dict:
        """生成实验室检查结果"""
        # 肌酐（μmol/L）：正常范围44-133，随年龄增加
        creatinine = random.uniform(60, 120) + (age - 50) * 0.5
        
        # 总胆固醇（mmol/L）：正常<5.2
        total_cholesterol = random.uniform(4.0, 6.5)
        
        # HDL胆固醇（mmol/L）：正常>1.0
        hdl_cholesterol = random.uniform(0.9, 2.0)
        
        # 空腹血糖（mmol/L）：正常3.9-6.1，糖尿病患者偏高
        fasting_glucose = random.uniform(6.5, 9.0)
        
        # HbA1c（%）：正常<6.5%，糖尿病患者偏高
        hba1c = random.uniform(6.5, 9.0)
        
        return {
            "creatinine": round(creatinine, 1),
            "total_cholesterol": round(total_cholesterol, 2),
            "hdl_cholesterol": round(hdl_cholesterol, 2),
            "fasting_glucose": round(fasting_glucose, 2),
            "hba1c": round(hba1c, 1)
        }
    
    def generate_medications(self, diagnoses: List[str]) -> List[str]:
        """生成用药列表"""
        medications = []
        
        if "type_2_diabetes" in diagnoses:
            medications.append("metformin")
        
        if "hypertension" in diagnoses:
            medications.append("irbesartan")
        
        if "dyslipidemia" in diagnoses or random.random() < 0.3:
            medications.append("atorvastatin")
        
        return medications
    
    def generate_vital_signs(self) -> Dict:
        """生成生命体征"""
        return {
            "systolic_bp": random.randint(120, 160),
            "diastolic_bp": random.randint(70, 100),
            "heart_rate": random.randint(60, 100),
            "bmi": round(random.uniform(22, 30), 1)
        }
    
    def generate(self, n: int = 100) -> List[Dict]:
        """
        生成虚拟患者
        
        Args:
            n: 患者数量
        
        Returns:
            患者列表
        """
        patients = []
        
        for i in range(n):
            age = random.randint(35, 80)
            gender = random.choice(["male", "female"])
            diagnoses = self.generate_diagnoses()
            lab_results = self.generate_lab_results(age, gender)
            medications = self.generate_medications(diagnoses)
            vital_signs = self.generate_vital_signs()
            
            # 计算病程
            diabetes_duration = random.randint(1, 20) if "type_2_diabetes" in diagnoses else 0
            
            patient = {
                "id": f"VP{i+1:04d}",
                "name": self.random_name(),
                "age": age,
                "gender": gender,
                "diagnoses": diagnoses,
                "lab_results": lab_results,
                "medications": medications,
                "vital_signs": vital_signs,
                "diabetes_duration": diabetes_duration,
                "has_cvd": random.random() < 0.3,
                "has_hypoglycemia_history": random.random() < 0.2,
                "is_smoker": random.random() < 0.2,
                "life_expectancy": "long" if age < 75 else "limited"
            }
            
            patients.append(patient)
        
        return patients
