import os
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if filename else None
        try:
            with open(path_data, "r") as f:
                data = json.load(f)
            self.data[data.name] = {i.get("key", "").lower(): i["value"] for i in data}
        except FileNotFoundError:
            return

    def save(self):
        path_save = str(self.data if self.data else None).replace("'", '"').rstrip()
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Create a sample data file to simulate loading from an existing database structure
    import os
    with open("src/test_data.json", "w") as f:
        json.dump({"a": 1, "b": 2}, f)

    load_file = "./test" if os.path.exists("./test") else None
    db.load(load_file or str(Path.cwd() / ".aliens.db"))

if __name__ == "__main__":
    run_aliens()
