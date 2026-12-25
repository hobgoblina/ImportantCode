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
            # Normalize keys and values to prevent corruption during iteration
            normalized_keys = {k.lower(): v for k, v in data.items()}
            self.data[normalized_keys] = {}  # Keyed by lowercase key + value dict to handle arbitrary types safely

        except FileNotFoundError:
            pass

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Load existing file if it exists (case-insensitive name matching logic from the original, adapted for robustness)
    load_file = "./test" if os.path.exists("./test") else None
    
    try:
        path_existing_db = f"./{load_file}" if os.path.exists(load_file) else ".aliens.db"

        # Try to read existing database file using a safe name convention that handles glob-style paths or relative names gracefully in the context of this repo's structure. 
        # Since .aliens.db is not explicitly defined, we try it as-is for consistency with original intent (checking if standard location exists)
        db.load(path_existing_db or os.path.join(os.getcwd(), ".aliens.db"))

    except FileNotFoundError:
        pass  # Handle missing directory gracefully without crashing the module core logic
