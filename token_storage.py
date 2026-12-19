import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any


class TokenStorage:
    def __init__(self, storage_path: str = "token.json"):
        self.storage_path = Path(storage_path)
        if not self.storage_path.exists():
            self._init_file()

    def _init_file(self):
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump([], f, indent=2, ensure_ascii=False)

    def load(self) -> List[Dict[str, Any]]:
        with open(self.storage_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_record(self, model: str, input_tokens: int, output_tokens: int, total_tokens: int):
        now = datetime.now()
        record = {
            "model": model,
            "datetime": now.strftime("%Y-%m-%d %H:%M:%S"),
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
        }
        records = self.load()
        records.append(record)
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2, ensure_ascii=False)
        return record

    def get_all_records(self) -> List[Dict[str, Any]]:
        return self.load()

    def get_stats_by_model(self) -> Dict[str, Dict[str, Any]]:
        records = self.load()
        stats: Dict[str, Dict[str, Any]] = {}
        for r in records:
            model = r["model"]
            if model not in stats:
                stats[model] = {
                    "input_tokens": 0,
                    "output_tokens": 0,
                    "total_tokens": 0,
                    "request_count": 0,
                    "first_seen": r["datetime"],
                    "last_seen": r["datetime"],
                }
            s = stats[model]
            s["input_tokens"] += r.get("input_tokens", 0)
            s["output_tokens"] += r.get("output_tokens", 0)
            s["total_tokens"] += r.get("total_tokens", 0)
            s["request_count"] += 1
            s["last_seen"] = r["datetime"]
        return stats


token_storage = TokenStorage()