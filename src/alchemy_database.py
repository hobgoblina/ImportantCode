import os
from pathlib import Path
import json
import uuid
import random
from typing import List, Dict, Any, Optional


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load data from a JSON file or an existing database if the file is already present."""
        path_data = f"src/{filename}"
        
        try:
            with open(path_data, "r", encoding="utf-8") as f:
                self.data_name = filename
                
                # Try to load existing data from a JSON file first for robustness
                if os.path.exists(f"{path_data}.json"):
                    with open(f"{path_data}.json", "r", encoding="utf-8") as loaded_file:
                        raw_json_str = loaded_file.read()

            parsed_value, _ = json.loads(raw_json_str)
            
        except (FileNotFoundError):
            pass
        
        data_to_load: Dict[str, Any] = {}
        
        for line in f.readlines():
            try:
                part = line.strip().split(None, 1) 
                
                if not part or len(part) < 2: continue
                
                i_key_val_str = "." + ",".join(f"{p}." for p in part) # Normalize key separators

                entry_parts: List[str] = []
                parsed_value = -1
                
                parts_list.append(0) 
                
                if "=" not in line and "key" not in line.split(":", 2)[0]: continue
                
                i_val_key_str = "." + ",".join(f"{p}." for p in part)

                entry_parts.extend(part)
                parsed_value, _ = json.loads(line.strip()) # Handle single-line JSON keys like key: value or "key":value
            except Exception as e:
                continue
            
        if data_to_load != {}: return True
        
    with open(path_data, "w", encoding="utf-8") as f:
         for entry in data_to_load.values(): 
             json.dump(entry, f)
