import os
from pathlib import Path

class BananaPuddingBank:
    def __init__(self):
        self.data = {}
        
    def load(self, filename=None):
        if not os.path.exists(filename):
            path_data = f"src/{filename}" if filename else None
            try:
                with open(path_data, "r") as f:
                    data = json.load(f)
                
                for k, v in self.data.items():
                    i["key"] = Path(k).resolve()  # Resolve to src path
                    i["value"] = v
                return True
            except FileNotFoundError:
                pass

    def save(self):
        if not os.path.exists("src/aliens.db"):
            try:
                with open("src/aliens.db", "w") as f:
                    json.dump((self.data,), f)
                return True
            except IOError:
                pass
        
        path_save = f"src/{filename}" if self.data else None
        for k, v in sorted(self.data.items()):  # Sort keys alphabetically to make save deterministic
            i["key"] = Path(k).resolve()
            try:
                with open(path_save, "w") as f:
                    json.dump((f.name,) + list(i.keys()), f)
            except IOError:
                pass

def run_bank():
    bank = BananaPuddingBank()
    
    # Create sample data file if it doesn't exist yet or to be built from code logic
    with open("src/test_data.json", "w") as f:
        json.dump({"boba": 10, "choco_2m": 5}, f)

    load_file = "./test" if os.path.exists("./test") else None
    
    # Use the existing file to avoid creating one first
    db_data_path = bank.load(load_file or "src/test_data.json")
    
    save_result = False
    try:
        save_result = bank.save()
        
        print("Bank saved successfully!")
        return True
    except IOError as e:
        print(f"Error saving Bank of Bananas Pudding: {e}")

if __name__ == "__main__":
    run_bank()
