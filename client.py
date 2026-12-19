from openai import OpenAI
from typing import Optional, List, Dict, Any
import httpx
from config import config_manager, ModelConfig
from token_storage import token_storage


class ModelClient:
    def __init__(self):
        self.configs = config_manager.get_configs()

    def _create_client(self, config: ModelConfig) -> OpenAI:
        return OpenAI(
            api_key=config.api_key,
            base_url=config.base_url,
            http_client=httpx.Client(timeout=60.0)
        )

    def chat_completion(self, model: str, messages: List[Dict[str, Any]], **kwargs) -> Dict[str, Any]:
        last_error = None

        for config in self.configs:
            if model not in config.models:
                continue

            try:
                client = self._create_client(config)
                response = client.chat.completions.create(
                    model=model,
                    messages=messages, # type: ignore
                    **kwargs
                ) # type: ignore
                result = response.model_dump()
                usage = result.get("usage", {})
                if usage:
                    token_storage.save_record(
                        model=model,
                        input_tokens=usage.get("prompt_tokens", 0),
                        output_tokens=usage.get("completion_tokens", 0),
                        total_tokens=usage.get("total_tokens", 0),
                    )
                return result
            except Exception as e:
                last_error = e
                continue

        raise Exception(f"所有配置均调用失败，最后错误: {last_error}")

    def list_models(self) -> Dict[str, Any]:
        all_models = []
        for config in self.configs:
            for model in config.models:
                all_models.append({
                    "id": model,
                    "object": "model",
                    "created": 0,
                    "owned_by": config.id
                })
        return {
            "object": "list",
            "data": all_models
        }

    def get_usage_stats(self) -> Dict[str, Dict[str, Any]]:
        return token_storage.get_stats_by_model()

    def get_usage_records(self) -> List[Dict[str, Any]]:
        return token_storage.get_all_records()


model_client = ModelClient()