"""实验数据生成主程序"""
import json
import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from simulation.virtual_patient import VirtualPatientGenerator
from backend.config import VIRTUAL_PATIENTS_DIR


def generate_virtual_patients(n: int = 100):
    """生成虚拟患者数据"""
    generator = VirtualPatientGenerator()
    patients = generator.generate(n)
    
    # 保存为JSON
    output_file = VIRTUAL_PATIENTS_DIR / "patients.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(patients, f, ensure_ascii=False, indent=2)
    
    print(f"已生成{len(patients)}名虚拟患者，保存至: {output_file}")
    return patients


if __name__ == "__main__":
    patients = generate_virtual_patients(100)
    print(f"生成完成！患者数量: {len(patients)}")
