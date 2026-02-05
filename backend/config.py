"""系统配置文件"""
import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).parent.parent

# API配置
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))

# 数据路径
DATA_DIR = BASE_DIR / "data"
VIRTUAL_PATIENTS_DIR = DATA_DIR / "virtual_patients"
EXPERIMENT_RESULTS_DIR = DATA_DIR / "experiment_results"
REPORTS_DIR = DATA_DIR / "reports"

# 确保数据目录存在
DATA_DIR.mkdir(exist_ok=True)
VIRTUAL_PATIENTS_DIR.mkdir(exist_ok=True)
EXPERIMENT_RESULTS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)

# CORS配置
CORS_ORIGINS = ["*"]

# 日志配置
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
