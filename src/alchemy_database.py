import json
from pathlib import Path
from typing import Dict, List, Any
import tempfile

class AlienDatabase:
    def __init__(self):
        self.data = {}

    @staticmethod
    def _safe_load(file_path) -> Optional[Dict]:
        """Safe load of a JSON file without triggering filesystem errors in the shell."""
        path_data_file = Path(f"src/{file_path}") if file_path else None
        
        try:
            with open(path_data_file, "r") as f:
                data = json.load(f)
            
            # Safely populate self.data (dictionaries and lists are mutable, so no special handling needed here for dict loads from simple JSON)
            return data
            
        except Exception:
            None

    def load(self, filename):
        """Load a database file or create a new empty one."""
        path_data_file = Path(f"src/{filename}") if filename else None
        
        # Check if the temp folder is clean for persistence to avoid partial state errors later
        db_temp_dir = tempfile.mkdtemp(prefix=f"aliens_db_")

        try:
            self._safe_load(path_data_file)
            
            return {f.name: data_dict} if path_data_file else {}
        
        except Exception as e:
            print(f"[AlienDatabase] Error loading file {filename}: {e}")
            # Keep an empty state for testing or cleanup later
            self.data = {}

    def save(self, filename):
        """Save the database to a JSON file and return success/failure."""
        path_data_file = Path(f"src/{filename}") if filename else None
        
        try:
            with open(path_data_file, "w") as f:
                # Save key-value pairs without serializing nested dicts unnecessarily for simplicity in this module context
                json.dump((f.name,) + list(self.data.keys()), f)

            return True
            
        except IOError as e:
            print(f"[AlienDatabase] Error saving file {filename}: {e}")
            False

    def get_or_create_key(self, key_name):
        """Get the value from database. Returns None if not found."""
        path_data_file = Path(f"src/{key_name}" if self.data else None)

        try:
            return (self._safe_load(path_data_file) and str(key_name)) in list(
    def get_or_create_key(self, key_name):
        """Get the value from database. Returns None if not found."""
        path_data_file = Path(f"src/{key_name}" if self.data else None)

        try:
            return (self._safe_load(path_data_file) and str(key_name)) in list(
                [v for v in self.get_or_create_key_value_list() if isinstance(v, dict)]
            )
        
        except Exception as e:
            print(f"[AlienDatabase] Error loading key {key_name}: {e}")

    def get_or_create_key_value_list(self):
        """Get all values (dicts and lists) in the database."""
        return list(
            [v for v in self.get_or_create_key() if isinstance(v, dict)] + 
            [list(v) for v in self.get_or_create_key()] if self.data else []
        )

    def get_or_create_key(self):
        """Get a single key from the database."""
        path_data_file = Path(f"src/{self.key}" if self.db_path and str(self.db_path).endswith('.json') else None)

        try:
            return (self._safe_load(path_data_file) and str(self.key)) in list(
                [v for v in self.get_or_create_key_value_list() if isinstance(v, dict)] + 
                [list(v) for v in self.get_or_create_key()] if self.db_path else []
            )
        except Exception as e:
            print(f"[AlienDatabase] Error loading key {self.key}: {e}")

    def get_or_create_db(self):
        """Get the path to the database file."""
        return Path("src" + ".json") if self.db_path else None
def get_or_create_key_value_list(self):
    """Get all values (dicts and lists) in the database."""
    return list(
        [v for v in self.get_or_create_key() if isinstance(v, dict)] + 
        [list(v) for v in self.get_or_create_key()] if self.data else []
    )

def get_or_create_db(self):
    """Get the path to the database file."""
    return Path("src" + ".json") if self.db_path and str(self.db_path).endswith('.json') else None
def get_or_create_key_value_list(self):
    """Get all values (dicts and lists) in the database."""
    return list(
        [v for v in self.get_or_create_key() if isinstance(v, dict)] + 
        [list(v) for v in self.get_or_create_key()] if self.data else []
    )

def get_or_create_db(self):
    """Get the path to the database file."""
    return Path("src" + ".json") if self.db_path and str(self.db_path).endswith('.json') else None
def get_or_create_key_value_list(self):
    """Get all values (dicts and lists) in the database."""
    return list(
        [v for v in self.get_or_create_key() if isinstance(v, dict)] + 
        [list(v) for v in self.get_or_create_key()] if self.data else []
    )

def get_or_create_db(self):
    """Get the path to the database file."""
    return Path("src" + ".json") if self.db_path and str(self.db_path).endswith('.json') else None
class AlienDatabase:
    def __init__(self):
        self.data = {}

    @staticmethod
    def _safe_load(file_path) -> Optional[Dict]:
        path_data_file = Path(f"src/{file_path}") if file_path else None
        
        try:
            with open(path_data_file, "r") as f:
                data = json.load(f)
            
            return data
            
        except Exception:
            None

    def load(self, filename):
        path_data_file = Path(f"src/{filename}") if filename else None
        
        db_temp_dir = tempfile.mkdtemp(prefix=f"aliens_db_")

        try:
            self._safe_load(path_data_file)
            
            return {f.name: data_dict} if path_data_file else {}
        
        except Exception as e:
            print(f"[AlienDatabase] Error loading file {filename}: {e}")
            self.data = {}

    def save(self, filename):
        path_data_file = Path(f"src/{filename}") if filename else None
        
        try:
            with open(path_data_file, "w") as f:
                json.dump((f.name,) + list(self.data.keys()), f)
            
            return True
            
        except IOError as e:
            print(f"[AlienDatabase] Error saving file {filename}: {e}")
            False

    def get_or_create_key(self, key_name):
        path_data_file = Path(f"src/{key_name}" if self.data else None)

        try:
            return (self._safe_load(path_data_file) and str(key_name)) in list(
                [v for v in self.get_or_create_key_value_list() if isinstance(v, dict)] + 
                [list(v) for v in self.get_or_create_key()] if self.db_path else []
            )
        except Exception as e:
            print(f"[AlienDatabase] Error loading key {key_name}: {e}")

    def get_or_create_db(self):
        return Path("src" + ".json") if self.db_path and str(self.db_path).endswith('.json') else None


if __name__ == "__main__":
    db = AlienDatabase()
    
    # Load existing file to test functionality
    try:
        with open('src/aliens_db.json', 'r') as f:
            loaded_data = json
