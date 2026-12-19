import json
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


class ModelConfig(BaseModel):
    id: str
    api_key: str
    base_url: str
    models: List[str] = Field(default_factory=list)


class ConfigManager:
    def __init__(self, config_path: str = "models.json"):
        self.config_path = Path(config_path)
        self._configs: List[ModelConfig] = []
        self.load()

    def load(self) -> List[ModelConfig]:
        if not self.config_path.exists():
            self._create_default()
        with open(self.config_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self._configs = [ModelConfig(**item) for item in data]
        self._configs.sort(key=lambda x: int(x.id) if x.id.isdigit() else float('inf'))
        return self._configs

    def _create_default(self):
        default_config = [
            {
                "id": "1",
                "api_key": "your-api-key-here",
                "base_url": "https://api.openai.com/v1",
                "models": ["gpt-4", "gpt-3.5-turbo"]
            },
            {
                "id": "2",
                "api_key": "your-api-key-here",
                "base_url": "https://api.deepseek.com/v1",
                "models": ["deepseek-chat", "deepseek-coder"]
            },
            {
                "id": "3",
                "api_key": "your-api-key-here",
                "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
                "models": ["gemini-1.5-flash", "gemini-1.5-pro"]
            }
        ]
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(default_config, f, indent=2, ensure_ascii=False)

    def get_configs(self) -> List[ModelConfig]:
        return self._configs

    def find_model(self, model_name: str) -> Optional[ModelConfig]:
        for config in self._configs:
            if model_name in config.models:
                return config
        return None

    def get_all_models(self) -> Dict[str, List[str]]:
        result = {}
        for config in self._configs:
            result[config.id] = config.models
        return result

    def save(self):
        data = [c.model_dump() for c in self._configs]
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def create_config(self, api_key: str, base_url: str, models: List[str]) -> ModelConfig:
        existing_ids = [int(c.id) for c in self._configs if c.id.isdigit()]
        new_id = str(max(existing_ids) + 1) if existing_ids else "1"
        config = ModelConfig(id=new_id, api_key=api_key, base_url=base_url, models=models)
        self._configs.append(config)
        self.save()
        return config

    def update_config(self, config_id: str, api_key: str, base_url: str, models: List[str]) -> ModelConfig:
        for i, c in enumerate(self._configs):
            if c.id == config_id:
                self._configs[i] = ModelConfig(id=config_id, api_key=api_key, base_url=base_url, models=models)
                self.save()
                return self._configs[i]
        raise ValueError(f"Config with id {config_id} not found")

    def delete_config(self, config_id: str):
        for i, c in enumerate(self._configs):
            if c.id == config_id:
                del self._configs[i]
                self.save()
                return
        raise ValueError(f"Config with id {config_id} not found")

    def reorder_configs(self, ordered_ids: List[str]):
        id_map = {c.id: c for c in self._configs}
        new_configs = [id_map[cid] for cid in ordered_ids if cid in id_map]
        for i, c in enumerate(new_configs):
            c.id = str(i + 1)
        self._configs = new_configs
        self.save()


config_manager = ConfigManager()