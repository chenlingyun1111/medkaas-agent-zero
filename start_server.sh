#!/bin/bash
# 启动医学Agent系统后端服务

echo "正在启动医学Agent系统后端服务..."

# 检查依赖是否安装
if ! python -c "import fastapi" 2>/dev/null; then
    echo "正在安装依赖..."
    pip install -r requirements.txt
fi

# 启动服务
cd "$(dirname "$0")"
PYTHONPATH=. python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
