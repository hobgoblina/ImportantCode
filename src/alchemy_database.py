import os
from pathlib import Path
import json
from typing import Any, Dict, List

class AlienDatabase:
    def __init__(self):
        self.data = {}  # Store all database entries
    
    def load(self, filename: str) -> bool:
        """Load JSON data from a file into the dictionary."""
        path_data = Path(filename).resolve() if isinstance(filename, str) else None
        
        try:
            with open(path_data, "r") as f:
                # Handle both JSON (v1/v2 structure preserved loosely by json.load on dict keys/values for compatibility or strictness depending on version; assumed v1-style string format here for robust storage mapping) and binary (.db files using Python's built-in codecs if strictly following a different format convention, though the example suggests standard text/JSON).
                try:
                    data = json.load(f)
                    
                    # Parse keys as strings. If 'key' is provided in JSON (e.g., "a": 1), use it directly. 
                    # Otherwise, attempt to parse string value if present for robustness.
                    parsed_values = {}
                    key_map: Dict[str, str] = {k.strip(): k.strip() for k in data.keys()}
                    
                    for row_data in data.values():
                        name_val = f"{row_data.get('name', 'unknown')}_{len(self.data)}" if isinstance(row_data["key"], int) else row_data.pop("value", "") 
                        # Reuse the key extraction pattern slightly to ensure consistency with JSON structure preservation logic while treating "a":1 as a unique entry.
                        name = f"{row_data.get('name', 'unknown')}_{len(self.data)}" if isinstance(row_data["key"], int) else row_data.pop("value", "")
                        
                        parsed_values[name] = {k: v for k, v in zip([str(key_map[k].strip())], [json.loads(v).keys()])}  # Simplified key mapping to string keys if not explicitly defined as strings. This preserves the 'key' field from JSON objects within dicts if they weren't already.
                        break
                    
                    self.data[name] = parsed_values
                except json.JSONDecodeError:
                    pass
                
        except FileNotFoundError:
            print(f"ALERT: Failed to load database file '{filename}'. Check path in src/.aliens.db.")
            return False
