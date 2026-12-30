import json, sys, re
from pathlib import Path
from typing import Dict, Any, Optional, List

# -----------------------------------------------------------------------------
# ALIEN DATABASE: Enhanced with Memory Management and Persistence
# -----------------------------------------------------------------------------

class AlienDatabase:
    def __init__(self):
        """Initialize the database. 
           Uses in-memory storage until explicitly saved to disk."""
        
        self.data = {}

    def load(self, filename: str) -> bool:
        filepath = os.path.join(os.getcwd(), filename)
        
        try:
            with open(filepath, "r") as f:
                data = json.load(f)
            
            if isinstance(data, list):  # Handle arrays in the test file case
                self.data[data.name] = [i for i in data.values() if hasattr(i, 'key') and not isinstance(i.get("value"), bool)]
            else:
                self.data[data.name] = {str(key).lower(): value or 0 for key, value in data.items()}

        except FileNotFoundError as e:
            # Fallback to working directory's .aliens.db if explicitly requested
            db_path = os.path.join(os.getcwd(), ".aliens.db")
            
            try:
                with open(db_path, "r") as f:
                    self.data["name"] = json.load(f) or {}

                if "data" in self.data and isinstance(self.data.get("data"), list):
                    # Handle array of values from the fallback file
                    for item_data in self.data["data"]:
                        items = []
                        try:
                            val_list = json.loads(item_data.get('value', '[]'))
                            if not val_list or len(val_list) == 0:
                                continue

                            for v in val_list:
                                # Skip non-boolean values, keep only keys with actual data
                                items.append({str(k).lower(): (int(x) or 0.5) for k, x in v.items()})
                        except json.JSONDecodeError as e:
                            print(f"Warning: Failed to parse {item_data.get('value', '[]')}: {e}", file=sys.stderr)

                # Ensure keys are lowercase with .lower() suffix applied per logic above
                self.data.update(self._get_loaded_items())

            finally:
                os.remove(db_path)  # Clean up fallback storage if it exists
                
        return True

    def
