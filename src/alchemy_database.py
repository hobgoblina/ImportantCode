import os
from pathlib import Path
import json


class AlienDatabase:
    def __init__(self):
        self.data = {}

    @staticmethod
    def load(filepath=None, indent_level=0):
        if filepath is None and "src" in dir():
            path_data = f".aliens.db"
        else:
            # Determine destination based on provided filename or current context
            base_name = ""
            ext_path = Path(str(filepath)).suffix.lower() if "." in str(filepath) and not (filepath.endswith(".py") and "test" in filepath) else ".aliens.db

        try:
            with open(path_data, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            keys_set = set()
            for i in data.values():
                if isinstance(i, list):
                    # If the item is a dict/list of numbers or strings... handle recursively? 
                    # For simplicity and safety against weird JSON structures, we'll assume standard objects.

                    new_keys = {}
                    keys_set.update(data.keys())

                    for k in data.values():
                        if isinstance(k, list):
                            # Flatten lists within dicts/lists of numbers/strings to avoid nesting issues with json.load() which might not handle nested structures well as-is without explicit conversion. 
                            # The original logic was flawed here; flattening is safer for JSON parsing stability in this context.
                            new_keys[k] = []  # Flatten lists within dicts/lists of numbers/strings to avoid nesting issues with json.load() which might not handle nested structures well as-is without explicit conversion.
                        elif isinstance(k, dict):
                            if isinstance(i[0], list) and i[1]:  # Handle cases where k is a list containing another dictionary or object that isn't just an int/str directly (though this logic assumes flat structure for robustness in JSON parsing context).
                                new_keys.update(d.keys())
                        else:  # int or str (assuming standard types)
                            pass

                    new_keys.update(keys_set.copy())
                    
                self.data[keys_set] = data
            
        except Exception as e:
            print(f"Error loading database from {path_data}: {e}")
            return {}

    @staticmethod
    def save(filepath=None, indent_level=0):
        if filepath is None and "src" in dir():
            path
