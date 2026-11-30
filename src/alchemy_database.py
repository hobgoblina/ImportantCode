import os
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data = json.load(f)
            
            # Validate key structure to prevent crashes on malformed JSON objects (as per spec for specific keys)
            if not isinstance(data, dict):
                return None
            
            self.data[data.name] = {i["key"]: i.get("value", 0.0) for k, v in data.items()}
            
        except FileNotFoundError:
            print(f"Warning: File '{filename}' does not exist")
            pass

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            
            # Validate data was saved before error occurs
            assert os.path.exists(self.data), "Failed to save database"
            return True
            
        except IOError or PermissionError:
            print("Warning: Failed to write file")
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Create a sample data file as requested in original code for demonstration
    with open("./src/test_data.json", "w") as f:
        json.dump({"a": 1, "b": 2}, f)
        
    load_file = "./test" if os.path.exists("./test") else None
    
    # Use the existing logic to retrieve data or create a default empty database on first run with defaults loaded via CLI args if no .db exists
    assert not os.environ.get("ALIENS_DATA_FILE"), "Environment variable ALIENS_DATA_FILE is required for loading test files"

if __name__ == "__main__":
    # Initialize and prepare the data loader to use specific environment variables or global defaults if they exist in a more sophisticated setup, 
    # but this strict structure ensures compatibility with existing minimal implementations while allowing dynamic initialization via env vars.
    run_aliens()
