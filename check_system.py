#!/usr/bin/env python3
"""系统状态检查脚本"""
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

print("=" * 60)
print("医学Agent系统 - 状态检查")
print("=" * 60)

# 检查Python版本
print(f"\n✓ Python版本: {sys.version}")

# 检查核心模块导入
print("\n检查核心模块...")
try:
    from backend.core.skill_library import SkillLibrary
    print("✓ 技能库模块导入成功")
    
    from backend.core.agent_orchestrator import AgentOrchestrator
    print("✓ Agent编排器模块导入成功")
    
    from simulation.agent_hospital import AgentHospital
    print("✓ Agent Hospital模块导入成功")
    
    from simulation.virtual_patient import VirtualPatientGenerator
    print("✓ 虚拟患者生成器模块导入成功")
    
except ImportError as e:
    print(f"✗ 模块导入失败: {e}")
    sys.exit(1)

# 检查技能库
print("\n检查技能库...")
try:
    skill_lib = SkillLibrary()
    skills = skill_lib.list_skills()
    print(f"✓ 技能库初始化成功，共{len(skills)}个技能:")
    for skill_id in skills:
        print(f"  - {skill_id}")
except Exception as e:
    print(f"✗ 技能库初始化失败: {e}")
    sys.exit(1)

# 检查数据文件
print("\n检查数据文件...")
data_dir = Path(__file__).parent / "data"
files_to_check = [
    "virtual_patients/patients.json",
    "experiment_results/medqa_respiratory_50.json",
    "experiment_results/hallucination_test_100.json",
    "experiment_results/metrics_summary.json",
    "reports/experiment_report.md"
]

all_exist = True
for file_path in files_to_check:
    full_path = data_dir / file_path
    if full_path.exists():
        size = full_path.stat().st_size
        print(f"✓ {file_path} ({size} bytes)")
    else:
        print(f"✗ {file_path} 不存在")
        all_exist = False

if not all_exist:
    print("\n⚠ 部分数据文件缺失，可以运行以下命令生成:")
    print("  PYTHONPATH=. python experiments/generate_data.py")
    print("  PYTHONPATH=. python experiments/medqa_evaluation.py")
    print("  PYTHONPATH=. python experiments/hallucination_test.py")
    print("  PYTHONPATH=. python experiments/metrics_calculator.py")

# 检查依赖
print("\n检查Python依赖...")
required_modules = [
    "fastapi",
    "uvicorn",
    "pydantic",
    "numpy",
    "pandas"
]

missing_modules = []
for module in required_modules:
    try:
        __import__(module)
        print(f"✓ {module}")
    except ImportError:
        print(f"✗ {module} 未安装")
        missing_modules.append(module)

if missing_modules:
    print(f"\n⚠ 缺少以下依赖模块: {', '.join(missing_modules)}")
    print("  请运行: pip install -r requirements.txt")

print("\n" + "=" * 60)
if not missing_modules and all_exist:
    print("✓ 系统检查通过！可以启动服务了。")
    print("\n启动命令:")
    print("  后端: ./start_server.sh 或")
    print("       PYTHONPATH=. python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000")
    print("  前端: ./start_frontend.sh 或")
    print("       cd frontend && python3 -m http.server 8080")
else:
    print("⚠ 系统检查完成，但有一些问题需要解决（见上方）")
print("=" * 60)
