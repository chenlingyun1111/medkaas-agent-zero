# 快速启动指南

## 前置要求

1. Python 3.8+
2. pip包管理器

## 启动步骤

### 1. 安装依赖

```bash
cd medical-agent-system
pip install -r requirements.txt
```

### 2. 启动后端服务

**方式一：使用启动脚本**
```bash
./start_server.sh
```

**方式二：手动启动**
```bash
cd medical-agent-system
PYTHONPATH=. python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

后端服务将在 http://localhost:8000 启动

### 3. 启动前端服务

**方式一：使用启动脚本**
```bash
./start_frontend.sh
```

**方式二：手动启动**
```bash
cd medical-agent-system/frontend
python3 -m http.server 8080
```

前端界面将在 http://localhost:8080 访问

### 4. 访问系统

1. 打开浏览器访问: http://localhost:8080
2. 系统会自动连接后端API (http://localhost:8000)

## API文档

启动后端服务后，可以访问：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 测试API

```bash
# 测试根路径
curl http://localhost:8000/

# 获取Agent列表
curl http://localhost:8000/api/agents

# 获取技能列表
curl http://localhost:8000/api/skills

# 执行技能示例
curl -X POST http://localhost:8000/api/skills/skill-egfr-calc/execute \
  -H "Content-Type: application/json" \
  -d '{"params": {"creatinine": 85, "age": 58, "gender": "female"}}'
```

## 常见问题

### 端口被占用

如果8000端口被占用，可以修改端口：
```bash
PYTHONPATH=. python -m uvicorn backend.main:app --host 0.0.0.0 --port 8001
```

然后修改 `frontend/index.html` 中的 `API_BASE` 为 `http://localhost:8001/api`

### 依赖安装失败

如果pip安装失败，可以尝试：
```bash
pip install --upgrade pip
pip install fastapi uvicorn pydantic numpy pandas scipy
```

### 前端无法连接后端

1. 确认后端服务正在运行
2. 检查浏览器控制台是否有CORS错误
3. 确认API_BASE地址正确

## 系统功能

- ✅ Agent管理：查看和管理所有Agent
- ✅ 技能库：执行4个核心临床技能
- ✅ 知识库：检索医学指南和标准
- ✅ 经验基：查看成功/失败案例
- ✅ 对话功能：与AI医疗助手交互
