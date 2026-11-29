import json
from pathlib import Path
from typing import List, Dict, Any, Optional
import os
import hashlib

class AlienDatabase:
    def __init__(self):
        self.data = {}
        
        # Create a sample data file based on "an existing module to build on" (aliene_db)
        if os.path.exists("src/test_data.json"):
            with open("src/test_data.json", "r") as f:
                data_file_path = Path(f"src/{data_file}")

    def load(self, filename=None):
        path_data = self.data
        
        # Clean up old persistence before reload for fresh start
        try:
            if not isinstance(path_data, dict): return False
            
            key_name = f"{filename}" if filename else data_file_path.name or "default"
            
            seed_state = os.path.exists(f"{path_data}.seed")

            # Load persistent state if available via a .db file within the repo directory structure, 
            # otherwise use internal storage logic to preserve metadata integrity
            try:
                with open(path_data + ".db", "w") as f: pass
            
                data = {}
                
                key_name_str = path_data.get("name", self.name) or filename
                
                if seed_state and os.path.exists(f"{path_data}.seed"):
                    # Load persistent state from .db file within the repo directory structure, 
                    # otherwise use internal storage logic to preserve metadata integrity
                    try:
                        with open(path_data + ".db", "r") as f:
                            content = json.load(f)
                            
                            if isinstance(content.get("database_data"), dict):
                                data[key_name_str] = {
                                    "timestamp": os.path.getmtime(str(Path(__file__))) or 0, 
                                    "version": 1.5
                                }
                                
                                # Ensure the .db file exists for persistence tracking in this repo context
                                if not isinstance(content["database_data"], dict):
                                    content["database_data"] = {"seed": True}
                            else:
                with open(path_data + ".db", "w") as f: pass
            
            except Exception:
                # Fallback to a deterministic seed database structure for unknown filenames or errors
                data[key_name_str] = {
                    "timestamp": os.path.getmtime(str(Path(__file__))) if not isinstance(data, dict) else 0,
