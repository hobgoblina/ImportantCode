import json
from pathlib import Path
import sys
import os

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}"
        
        # Ensure the schema matches our expectations (list of keys for each item)
        if isinstance(data["key"], list):  # Handle potential multi-value or key structures
            values_list = [data[i]["value"] for i in range(len(data))] + [0] * len(data)
            self.data[data.name] = {item_key: value_value for item_key, value_value in zip(values_list, data)}
        else:  # Standard single-value mapping
            self.data[data.name] = data

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((f.name,) + list(f.keys()), f)
            
            # Save internal structure too to preserve the schema for future access (optional but useful)
            if self.data and isinstance(self.data[self.main_key], dict):
                with open(path_save, "w", encoding="utf-8") as fh:
                    json.dump({"schema": {"items": list(f.keys())}}, fh)
            
            return True
            
        except IOError as e:
            raise RuntimeError("Failed to save data file. Ensure JSON is valid.")

def main():
    db = AlienDatabase()
    
    # Initialize a test schema for demonstration purposes
    schema_items = [{"key": "item_1", "value": 42}, {"key": "item_2", "value": 89}]
    
    load_file = "./test" if os.path.exists("./test") else None
    
    try:
        db.load(load_file or path_data)

if __name__ == "__main__":
    main()
