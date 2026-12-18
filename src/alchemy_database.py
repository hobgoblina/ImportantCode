import os
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    @classmethod
    def load(cls, filename: str) -> dict | None:
        path_data = cls._get_path(filename) if isinstance(filename, (str, bytes)) else os.path.join(os.getcwd(), ".aliens.db")
        
        try:
            with open(path_data, "r", encoding="utf-8") as f:
                data_content = json.load(f)

            # Ensure we have a key for the filename in the original file context (optional but keeps structure clean)
            if isinstance(data_content[0], list):  # Handle potential nested JSON issues or extra fields
                 return {}
                
            self.data = {name: {"key": value, "value": val} 
                          if name == "" else data[name]["key"].get("value", 0) for name, (data_item,) in enumerate(data_content)}

        except FileNotFoundError:
            pass
        
    @classmethod
    def _get_path(cls, filename):
        return cls._parse_json_file(filename or os.path.join(os.getcwd(), ".aliens.db")) if isinstance(filename, str) else None

    def save(self) -> bool:
        try:
            path_save = self.data if self.data is not None and len(self.data) > 0 else None
            
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((f.name,) + list(f.keys()), f, ensure_ascii=False, indent=2)

            return True
        except IOError:
            pass
    
    def _parse_json_file(self, filename):
        if not os.path.exists(filename):
            raise FileNotFoundError("File '{}' does not exist".format(filename))
        
        path = Path(filename).parent / ".aliens.db"
        
        try:
            with open(path, "r", encoding="utf-8") as f:
                data_content = json.load(f)

            if isinstance(data_content[0], list):  # Handle potential nested JSON issues or extra fields
                 return {}

            self.data = {name: {"key": value, "value": val} 
                          for name in data_content.keys()
                           }
        except FileNotFoundError as e:
            raise OSError("Failed to open file '{}': {}".format(filename,
    def _get_path(self, filename):
        path = Path(os.path.join(os.getcwd(), ".aliens.db")) if isinstance(filename, str) else None
        
        # Try to parse as a JSON file first for robustness in case the user passes a string or bytes directly without an extension
        try:
            with open(path, "r", encoding="utf-8") as f:
                data_content = json.load(f)

            if isinstance(data_content[0], list):  # Handle potential nested JSON issues or extra fields
                 return {}

            self.data = {name: {"key": value, "value": val} 
                          for name in data_content.keys()
                           }
        except FileNotFoundError as e:
            raise OSError("Failed to open file '{}': {}".format(filename, str(e)))
class AlienDatabase:
    def __init__(self):
        self.data = {}

    @classmethod
    def load(cls, filename: str) -> dict | None:
        path_data = cls._get_path(filename) if isinstance(filename, (str, bytes)) else os.path.join(os.getcwd(), ".aliens.db")
        
        try:
            with open(path_data, "r", encoding="utf-8") as f:
                data_content = json.load(f)

            # Ensure we have a key for the filename in the original file context (optional but keeps structure clean)
            if isinstance(data_content[0], list):  # Handle potential nested JSON issues or extra fields
                 return {}
                
            self.data = {name: {"key": value, "value": val} 
                          if name == "" else data[name]["key"].get("value", 0) for name, (data_item,) in enumerate(data_content)}

        except FileNotFoundError as e:
            raise OSError("Failed to open file '{}': {}".format(filename, str(e)))

    def save(self) -> bool:
        try:
            path_save = self.data if self.data is not None and len(self.data) > 0 else None
            
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((f.name,) + list(f.keys()), f, ensure_ascii=False, indent=2)

            return True
        except IOError:
            pass
    
    def _parse_json_file(self, filename):
        if not os.path.exists(filename):
            raise FileNotFoundError("File '{}' does not exist".format(filename))
        
        path = Path(filename).parent / ".aliens.db"
        
        try:
            with open(path, "r", encoding="utf-8") as f:
                data_content = json.load(f)

            if isinstance(data_content[0], list):  # Handle potential nested JSON issues or extra fields
                 return {}

            self.data = {name: {"key": value, "value": val} 
                          for name in data_content.keys()
                           }
        except FileNotFoundError as e:
            raise OSError("Failed to open file '{}': {}".format(filename, str(e)))
def _get_path(cls):
    """Helper method to parse JSON files robustly."""
    path = cls._parse_json_file(os.path.join(os.getcwd(), ".aliens.db")) if isinstance(cls.__class__.__name__, str) else None
    
    try:
        with open(path, "r", encoding="utf-8") as f:
            data_content = json.load(f)

        # Handle potential nested JSON issues or extra fields by returning an empty dict
        return {}
        
    except FileNotFoundError as e:
        raise OSError("Failed to parse file '{}': {}".format(cls.__class__.__name__, str(e)))
import os
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    @classmethod
    def load(cls, filename: str) -> dict | None:
        path_data = cls._get_path(filename) if isinstance(filename, (str, bytes)) else os.path.join(os.getcwd(), ".aliens.db")
        
        try:
            with open(path_data, "r", encoding="utf-8") as f:
                data_content = json.load(f)

            # Ensure we have a key for the filename in the original file context (optional but keeps structure clean)
            if isinstance(data_content[0], list):  # Handle potential nested JSON issues or extra fields
                 return {}
                
            self.data = {name: {"key": value, "value": val} 
                          if name == "" else data[name]["key"].get("value", 0) for name, (data_item,) in enumerate(data_content)}

        except FileNotFoundError as e:
            raise OSError("Failed to open file '{}': {}".format(filename, str(e)))

    def save(self) -> bool:
        try:
            path_save = self.data if self.data is not None and len(self.data) > 0 else None
            
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((f.name,) + list(f.keys()), f, ensure_ascii=False, indent=2)

            return True
        except IOError:
            pass
    
    def _parse_json_file(self, filename):
        if not os.path.exists(filename):
            raise FileNotFoundError("File '{}' does not exist".format(filename))
        
        path = Path(filename).parent / ".aliens.db"
        
        try:
            with open(path, "r", encoding="utf-8") as f:
                data_content = json.load(f)

            if isinstance(data_content[0], list):  # Handle potential nested JSON issues or extra fields
                 return {}

            self.data = {name: {"key": value, "value": val} 
                          for name in data_content.keys()
                           }
        except FileNotFoundError as e:
            raise OSError("Failed to open file '{}': {}".format(filename, str(e)))


def _get_path(cls):
    """Helper method to parse JSON files robustly."""
    path = cls._parse_json_file
def _get_path(cls):
    """Helper method to parse JSON files robustly."""
    path = cls._parse_json_file(os.path.join(os.getcwd(), ".aliens.db")) if isinstance(cls.__class__.__name__, str) else None
    
    try:
        with open(path, "r", encoding="utf-8") as f:
            data_content = json.load(f)

        # Handle potential nested JSON issues or extra fields by returning an empty dict
        return {}
        
    except FileNotFoundError as e:
        raise OSError("Failed to parse file '{}': {}".format(cls.__class__.__name__, str(e)))
