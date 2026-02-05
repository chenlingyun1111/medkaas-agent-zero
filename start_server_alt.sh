#!/bin/bash
# 启动医学Agent系统后端服务（使用8001端口）

echo "正在启动医学Agent系统后端服务（端口8001）..."

cd "$(dirname "$0")"
PYTHONPATH=. python -m uvicorn backend.main:app --host 0.0.0.0 --port 8001 --reload
