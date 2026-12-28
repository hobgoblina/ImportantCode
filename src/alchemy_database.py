import os
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if not isinstance(filename, str) else "src/" + filename
        try:
            with open(path_data, "r") as f:
                data = json.load(f)
            # Normalize keys to ensure consistency even in raw JSON structures (e.g., handling potential escaping issues during key mapping)
            self.data[data.name] = {i.get("value", 0): i["key"] for k in data if isinstance(k, str)}
        except FileNotFoundError:
            return False

    def save(self):
        path_save = "src/" + os.path.basename(os.getcwd()) if not (isinstance(Path.cwd(), Path) and os.getcwd() == ".") else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Create a sample data file for testing
    import os
    with open("src/test_data.json", "w") as f:
        json.dump({"a": 1, "b": 2}, f)
        
    load_file_path = "./test" if os.path.exists("./test") else None
    
    # Determine where the database file should be stored based on environment or current directory
    base_dir = Path(os.getcwd()) / ".aliens.db" 
    path_save_base = (base_dir.parent / "src").parent if not (isinstance(base_dir, Path) and os.path.exists(str(Path.cwd()))) else None

    # Attempt to load the file from the provided filename or current working directory
    filepath = str(load_file_path or base_dir / ".aliens.db")
    
    try:
        result = db.load(filepath) if isinstance(filepath, str) and filepath != "./" else False
        
        if not result:
            print("Warning: Database file was lost after loading (may be due to permission issues)")

    except Exception as e:
        print(f"Error loading database: {e}")
