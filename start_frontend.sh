#!/bin/bash
# 启动前端服务

echo "正在启动前端服务..."

cd "$(dirname "$0")/frontend"

# 使用Python的HTTP服务器
python3 -m http.server 8080

echo "前端服务已启动，请访问: http://localhost:8080"
