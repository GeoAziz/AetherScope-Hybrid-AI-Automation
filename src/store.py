"""Storage helpers for saving JSON and CSV datasets."""
import os
import json
from typing import List, Dict
import pandas as pd
from . import config

def ensure_data_dir():
    os.makedirs(config.DATA_DIR, exist_ok=True)

def save_dataset(items: List[Dict], filename_prefix: str = "aetherscope") -> str:
    ensure_data_dir()
    ts = pd.Timestamp.utcnow().strftime("%Y%m%dT%H%M%SZ")
    json_path = os.path.join(config.DATA_DIR, f"{filename_prefix}-{ts}.json")
    csv_path = os.path.join(config.DATA_DIR, f"{filename_prefix}-{ts}.csv")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)
    try:
        df = pd.DataFrame(items)
        df.to_csv(csv_path, index=False)
    except Exception:
        # best-effort: skip CSV if DataFrame fails
        pass
    return json_path
