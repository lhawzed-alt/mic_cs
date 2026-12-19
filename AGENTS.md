# AI Model Gateway - 开发指南 (AGENTS.md)

本文件供 AI 代理阅读，了解项目结构、编码规范与开发流程。

## 项目概述

基于 Python (FastAPI + OpenAI SDK) 的多模型接口中控系统，支持多模型 Failover、配置 CRUD、Token 统计与 HTML 控制台。

## 核心文件

| 文件 | 职责 |
|------|------|
| `main.py` | FastAPI 应用，定义所有 API 路由 |
| `config.py` | 模型配置管理 (CRUD, 加载/保存 models.json) |
| `client.py` | OpenAI 客户端封装，实现 Failover 和 Token 记录 |
| `token_storage.py` | Token 使用记录持久化 (读写 token.json) |
| `console.html` | 前端控制台 UI |
| `models.json` | 模型配置数据文件 |
| `token.json` | Token 使用记录数据文件 |

## 编码规范

- 使用 Python 3.10+ 类型提示
- Pydantic 模型定义请求/响应结构
- 所有配置变更后需重新实例化 `ModelClient` 以生效
- Token 记录每次成功调用后自动写入 `token.json`
- 不要在代码中硬编码 API Key 或敏感信息

## 常用命令

```bash
# 激活虚拟环境
venv\Scripts\activate

# 启动服务
venv\Scripts\python main.py

# 安装依赖
venv\Scripts\pip install -r requirements.txt

# 运行测试
venv\Scripts\python test_models.py
venv\Scripts\python test_crud.py
```

## API 端点

- `GET /` - 根路径
- `GET /health` - 健康检查
- `GET /v1/models` - 模型列表
- `POST /v1/chat/completions` - 聊天补全 (自动 Failover)
- `GET /v1/configs` - 获取所有配置
- `POST /v1/configs` - 创建配置
- `PUT /v1/configs/{id}` - 更新配置
- `DELETE /v1/configs/{id}` - 删除配置
- `POST /v1/configs/reorder` - 重排优先级
- `GET /v1/usage` - Token 使用统计
- `GET /console` - HTML 控制台

## 注意事项

- `venv/`、`__pycache__/`、`.env`、`models.json`、`token.json` 已在 `.gitignore` 中忽略
- 修改 `models.json` 或 `token.json` 后无需重启服务，客户端会重新读取
- 修改 Python 代码后需重启 `main.py` 进程