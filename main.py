from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uvicorn
from client import model_client, ModelClient
from config import config_manager, ModelConfig
import sys
import os

if sys.stdout is None:
    sys.stdout = open(os.devnull, "w")

if sys.stderr is None:
    sys.stderr = open(os.devnull, "w")


app = FastAPI(title="AI Model Gateway", version="1.0.0")


class ChatMessage(BaseModel):
    role: str
    content: Any


class ChatCompletionRequest(BaseModel):
    model: str
    messages: List[ChatMessage]
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = None
    stream: Optional[bool] = False


class ChatCompletionResponse(BaseModel):
    id: str
    object: str
    created: int
    model: str
    choices: List[Dict[str, Any]]
    usage: Dict[str, int]


class ModelConfigRequest(BaseModel):
    api_key: str
    base_url: str
    models: List[str]


class ReorderRequest(BaseModel):
    ordered_ids: List[str]


@app.get("/v1/models")
async def list_models():
    return model_client.list_models()


@app.post("/v1/chat/completions")
async def chat_completions(request: ChatCompletionRequest):
    try:
        messages = []
        for msg in request.messages:
            content = msg.content
            if isinstance(content, list):
                content = "".join(
                    block.get("text", "") if isinstance(block, dict) else str(block)
                    for block in content
                )
            messages.append({"role": msg.role, "content": content})
        
        kwargs = {}
        if request.temperature is not None:
            kwargs["temperature"] = request.temperature
        if request.max_tokens is not None:
            kwargs["max_tokens"] = request.max_tokens
        if request.stream:
            kwargs["stream"] = True
        
        result = model_client.chat_completion(request.model, messages, **kwargs)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/v1/configs")
async def list_configs():
    configs = config_manager.get_configs()
    return {
        "configs": [c.model_dump() for c in configs]
    }


@app.post("/v1/configs")
async def create_config(request: ModelConfigRequest):
    try:
        config = config_manager.create_config(
            api_key=request.api_key,
            base_url=request.base_url,
            models=request.models
        )
        # 重新加载客户端以包含新配置
        global model_client
        model_client = ModelClient()
        return {"status": "ok", "config": config.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/v1/configs/{config_id}")
async def update_config(config_id: str, request: ModelConfigRequest):
    try:
        config = config_manager.update_config(
            config_id=config_id,
            api_key=request.api_key,
            base_url=request.base_url,
            models=request.models
        )
        global model_client
        model_client = ModelClient()
        return {"status": "ok", "config": config.model_dump()}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/v1/configs/{config_id}")
async def delete_config(config_id: str):
    try:
        config_manager.delete_config(config_id)
        global model_client
        model_client = ModelClient()
        return {"status": "ok"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/v1/configs/reorder")
async def reorder_configs(request: ReorderRequest):
    try:
        config_manager.reorder_configs(request.ordered_ids)
        global model_client
        model_client = ModelClient()
        return {"status": "ok"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/v1/usage")
async def get_usage():
    stats = model_client.get_usage_stats()
    records = model_client.get_usage_records()
    return {
        "stats": stats,
        "records": records
    }


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/console", response_class=HTMLResponse)
async def console():
    with open("./console.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/")
async def root():
    return {"message": "AI Model Gateway API", "console": "/console", "docs": "/docs"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8880)