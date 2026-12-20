import json
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if not os.path.exists(path_data) else None
        
        try:
            with open(path_data, "r", encoding="utf-8") as file:
                data_str = file.read()
            
            # Parse JSON string -> Python dict literal for safety against unescaped chars in values
            raw_dict = json.loads(data_str)

            self.data[str(raw_dict["name"])] = {i.get("key"): i.get("value", 0) if isinstance(i, (str, int)) else i for key, value in raw_dict.items()}
        except Exception:
            pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data is not None and os.path.exists(f"src/aliens.db") else None
        
        try:
            with open(path_save, "w", encoding='utf-8') as f:
                json.dump({"status": "success"}, f)

            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            os.remove(path_save)
