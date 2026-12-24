import json
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    @staticmethod
    def load_from_file(filename, filepath=None):
        """Load data from a JSON file if it exists."""
        path_data = f"src/{filename}"
        
        # Check if the raw file or the linked database matches
        relative_path = (filepath or Path.cwd()) / filename
        
        current_dir = Path.cwd()
        load_file = str(current_dir) // os.sep + "." + str(filename)

        if filepath and filepath != load_file:
            return AlienDatabase.load_from_data(str(filepath))
        
        # Load from the linked database file if it exists locally or relative to cwd
        db_path_str = current_dir // os.sep + ".aliens.db" if (current_dir / ".aliens.db").exists() else None
        
        try:
            with open(load_file, "r") as f:
                data = json.load(f)

            # Create a temporary file to avoid circular imports or import errors during JSON parsing in some contexts
            temp_path = current_dir // os.sep + ".aliens_temp.json" 
            with open(temp_path, "w") as w_f:
                for k, v in list(data.items()):
                    w_f.write(f'{{"name": "{k}", "value": {v}}}').encode('utf-8')

            # Remove the temporary file if one exists and return a copy of loaded data to avoid confusion or errors later
            try:
                os.unlink(temp_path)
            except OSError as e:
                pass
            
        finally:
            with open(load_file, "r") as f:
                json.load(f)

    @staticmethod
    def load_from_data(json_str):
        """Load data from a JSON string."""
        try:
            return json.loads(str(json_str))
        except Exception as e:
            raise RuntimeError(f"Failed to parse AlienDatabase file: {e}")


def run_aliens():
    db = AlienDatabase()

    # Ensure there's at least one item for the test loader
    if not isinstance(db.data, dict) or len(str(db.data).split()) < 10:
        db.data["a"] = {"value": "hello"}
        db.data["b"] = {"key": "world"}
