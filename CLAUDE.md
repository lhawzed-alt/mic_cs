# AI Model Gateway - Claude Code 使用说明 (CLAUDE.md)

本项目是一个基于 Python (FastAPI + OpenAI SDK) 的多模型接口中控系统。

## 项目目录

```
mic_cs/
├── main.py              # FastAPI 应用入口
├── config.py            # 模型配置管理
├── client.py            # OpenAI 客户端封装 (Failover, Token 记录)
├── token_storage.py     # Token 记录持久化
├── console.html         # HTML 控制台 UI
├── models.json          # 模型配置 (需填入真实 API Key)
├── token.json           # Token 使用记录
├── requirements.txt     # 依赖列表
└── .gitignore           # Git 忽略规则
```

## 常用操作

### 启动开发服务器

```powershell
cd C:\Users\sonic\Documents\mic_cs
venv\Scripts\python main.py
```

### 安装/更新依赖

```powershell
venv\Scripts\pip install -r requirements.txt
```

### 运行测试

```powershell
venv\Scripts\python test_models.py
venv\Scripts\python test_crud.py
```

## 配置说明

1. 编辑 `models.json`，填入真实的 `api_key`、`base_url` 和 `models` 列表
2. 启动服务后访问 `http://localhost:8000/console` 使用控制台 UI
3. 访问 `http://localhost:8000/docs` 查看 FastAPI 自动生成的 API 文档

## 关键设计

- **Failover 机制**：按 `id` 顺序依次尝试调用模型，任一失败自动切换下一个
- **Token 统计**：每次成功对话后自动记录输入/输出/总计 Token，带日期时间戳，持久化至 `token.json`
- **优先级排序**：控制台支持拖拽调整模型调用顺序，通过 `/v1/configs/reorder` 接口持久化