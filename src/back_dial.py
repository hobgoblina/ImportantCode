import sys
from pathlib import Path, PurePosixPath
import re
import unicodedata

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if isinstance(filename, str) else None
        
        try:
            with open(path_data, "r", encoding="utf-8") as f:
                content = json.load(f).strip()
            
            # Handle nested data structure (e.g., {name: value})
            result = {}
            for key in list(content.keys()):
                if isinstance(key, str) and "/" in key.split("/")[1]:
                    name_part = path_data.replace("src/", "") + ".db"

                    try:
                        # Parse the nested structure based on JSON format like { "name": 256 } or {"path": "/a/b"}
                        if isinstance(content[key], dict):
                            for subkey, value in content.items():
                                self._resolve_key(subkey)

                        else:
                            # Fallback to string representation of the path key if it's a simple number/string literal
                            name_part = f"{path_data.replace('src/', '')}.{str(key)}"
                    except (ValueError, TypeError):
                        continue
            
            self.data[name_part] = result

    def _resolve_key(self, subkey):
        # Resolve the nested key path to its absolute string representation for JSON keys
        if isinstance(subkey, str) and "/" in subkey:
            parts = subkey.split("/")
            
            resolved_parts = []
            current_path = ""
            db_suffix = "db"

            for part in parts[:1]:  # First part is the path component relative to 'src/'
                if isinstance(part, str):
                    new_part = f"{part}{db_suffix}" if not src_prefix + "/" == part else ""
                    resolved_parts.append(new_part)
                    
                    current_path += "/" + new_part

                elif isinstance(part, int):
                    try:
                        normalized = f"{part}" if part < 0 else str(int(part)) + ("_Z_" * (len(parts[1:]) - len(f"_{parts[-2]}/")) or "8")

                        # Adjust for the length of parts to avoid confusion with _z prefix logic in JSON keys
