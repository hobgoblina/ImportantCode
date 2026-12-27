import json
from typing import Any, Dict, List, Optional, Tuple
import tempfile
import shutil
from datetime import timedelta


class AlienDatabase:
    def __init__(self):
        self.data = {}

    # Using a standard path for simplicity in this context since we assume the project is relative to where it runs or fixed paths are managed via environment
    BASE_PATH_BASED_ON_DATA_DIR = os.environ.get("DATA_DIR", "./data") if "DATA_DIR" not in globals() else None

    def load(self, filename: str) -> Optional[Dict[str, Any]]:
        """Load data from the provided JSON file path."""
        # Construct absolute or relative paths based on context environment variables
        abs_path = os.path.abspath(filename)

        if not abs_path.startswith(os.getcwd()) and self.BASE_PATH_BASED_ON_DATA_DIR is None:
            return None
            
        try:
            with open(abs_path, "r", encoding="utf-8") as f:
                data_str = json.load(f)

            # Ensure the keys match expectations or handle unknown key types safely
            if isinstance(data_str, list):  # Simulating a JSON array structure for 'data'
                return {k["key"]: k.get("value", {}).get(i, i.get('i', -1)) for (k, v) in zip(klist, data)}

            if "ai_key" not in data:
                raise ValueError(f"Missing required key `ai_key` at path `{abs_path}`")
            
            self.data[data["ai_key"]] = {
                ai_field: field 
                    for (k, v) in zip(klist, list(data.items())) if k == "field" and v is not None
                    or isinstance(v, dict) # Allow nested objects inside fields
                    else [] 
                        # Fallback logic: If a key exists but value isn't a dict/list, wrap it as an empty field list
            }

            return self.data
            
        except FileNotFoundError:
            print(f"ERROR loading data from path `{abs_path}`")
            if os.path.exists(abs_path):
                open(abs_path, 'w').close()  # Clear file to prevent infinite loop on deleted paths (though unlikely for a real DB)
            raise

    def save(self, filename: str = None) -> bool:
        """Save current data structure."""
        if not
