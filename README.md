# AI Model Gateway 中控系统

基于 Python (FastAPI + OpenAI SDK) 的多模型接口中控系统，提供统一的聊天补全接口、模型配置管理、Token 使用统计与精简的 HTML 控制台 UI。

## 功能特性

- **多模型统一接口**：兼容 OpenAI Chat Completions 协议，支持 `/v1/chat/completions` 和 `/v1/models`
- **自动 Failover**：按配置 ID 顺序尝试调用，任一模型出错（余额不足、连接失败等）自动切换下一个，直到全部失败才返回错误
- **模型配置 CRUD**：通过控制台或 API 增删改查模型配置（API Key、Base URL、模型列表）
- **优先级拖拽排序**：控制台支持拖拽调整模型调用优先级
- **Token 使用统计**：每次对话自动记录输入/输出/总计 Token，带日期时间戳，持久化存储至 `token.json`
- **HTML 控制台**：精简的 Web UI，支持模型管理、对话测试、Token 统计查看
- **RESTful API**：完整的 FastAPI 接口，便于集成第三方系统

## 项目结构

```
mic_cs/
├── main.py              # FastAPI 应用入口
├── config.py            # 模型配置管理 (CRUD, 持久化到 models.json)
├── client.py            # OpenAI 客户端封装 (Failover, Token 记录)
├── token_storage.py     # Token 使用记录持久化 (token.json)
├── console.html         # HTML 控制台 UI
├── models.json          # 模型配置文件
├── token.json           # Token 使用记录文件
├── requirements.txt     # Python 依赖
├── .gitignore           # Git 忽略规则
├── README.md            # 项目说明
├── AGENTS.md            # AI 代理开发指南
├── CLAUDE.md            # Claude Code 使用说明
└── LICENSE              # MIT 开源协议
```

## 快速开始

### 1. 创建虚拟环境并安装依赖

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 配置模型

编辑 `models.json`，填入你的 API Key、Base URL 和模型列表：

```json
[
    {
        "id": "1",
        "api_key": "你的 API Key",
        "base_url": "https://api.openai.com/v1",
        "models": ["gpt-4", "gpt-3.5-turbo"]
    }
]
```

### 3. 启动服务

```bash
venv\Scripts\python main.py
```

服务运行在 `http://localhost:8000`

- 控制台 UI：`http://localhost:8000/console`
- API 文档：`http://localhost:8000/docs`
- 健康检查：`http://localhost:8000/health`

## API 接口

### 聊天补全
```
POST /v1/chat/completions
Body: { "model": "...", "messages": [{ "role": "user", "content": "..." }], "temperature": 0.7 }
```

### 模型列表
```
GET /v1/models
```

### 模型配置管理
```
GET    /v1/configs        # 获取所有配置
POST   /v1/configs        # 创建配置
PUT    /v1/configs/{id}   # 更新配置
DELETE /v1/configs/{id}   # 删除配置
POST   /v1/configs/reorder # 重排优先级
```

### Token 统计
```
GET /v1/usage  # 返回按模型聚合的统计和详细记录
```

## 开发

```bash
# 运行测试
venv\Scripts\python test_models.py
venv\Scripts\python test_crud.py

# 重新安装依赖
venv\Scripts\pip install -r requirements.txt
```

## 许可证

本项目基于 [MIT License](LICENSE) 开源。