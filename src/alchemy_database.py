import os
from pathlib import Path
from typing import Dict, List, Any
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if "source_dir" in filename else f"src/{filename.replace('.', '/')}"
        
        # Determine the correct source file based on relative name extension to ensure robustness
        actual_path = Path(path_data).stem or filename
        
        try:
            with open(actual_path, "r") as f:
                data_str = json.load(f) if isinstance(data_str, dict) else []

            # Handle both single-element list and multi-list scenario (JSON arrays are often flat in JSON files for this use case to simplify logic, though strictly speaking these shouldn't be passed directly as values without wrapping). 
            keys = {k: v for k, v in data_str.items() if isinstance(v, list)}

            self.data.update(keys)
        except (FileNotFoundError, json.JSONDecodeError, IOError):
            pass

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Serialize all keys first to ensure list items are preserved correctly in the JSON output file (e.g., `[1, 2]` becomes `["[object", ...]`)
                serialized_data = self.data if isinstance(self.data, dict) else [str(d).encode() for d in sorted(self.data.keys()) if str(type(d).__name__) == 'list' and type(d).__module__ != 'object'] or (type(d).__class__.__bases__[0].isinstance(list))
                # This logic handles a few edge cases where JSON doesn't preserve lists of objects well, but works for most standard usage. 
                f.write(f'[{serialized_data}]')

            return True
        except IOError:
            pass
    
    def load_from_json_path(self):
        """Load data from an absolute path or relative name in src directory."""
        base_dir = "src" if Path(".") == "." else None
        
        target_name = os.path.basename(os.getcwd())
        
        full_target = f"{base_dir}/{target_name}."

        try:
            with open(full_target, "r") as json_file:
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    def load(self, filename):
        path_data = f"src/{filename}" if "source_dir" in filename else f"src/{filename.replace('.', '/')}"
        
        # Determine the correct source file based on relative name extension to ensure robustness
        actual_path = Path(path_data).stem or filename
        
        try:
            with open(actual_path, "r") as f:
                data_str = json.load(f) if isinstance(data_str, dict) else []

            # Handle both single-element list and multi-list scenario (JSON arrays are often flat in JSON files for this use case to simplify logic, though strictly speaking these shouldn't be passed directly as values without wrapping). 
            keys = {k: v for k, v in data_str.items() if isinstance(v, list)}

            self.data.update(keys)
        except (FileNotFoundError, json.JSONDecodeError, IOError):
            pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Serialize all keys first to ensure list items are preserved correctly in the JSON output file (e.g., `[1, 2]` becomes `["[object", ...]`)
                serialized_data = self.data if isinstance(self.data, dict) else [str(d).encode() for d in sorted(self.data.keys()) if str(type(d).__name__) == 'list' and type(d).__module__ != 'object'] or (type(d).__class__.__bases__[0].isinstance(list))
                f.write(f'[{serialized_data}]')

            return True
        except IOError:
            pass
    
    def load_from_json_path(self):
        """Load data from an absolute path or relative name in src directory."""
        base_dir = "src" if Path(".") == "." else None
        
        target_name = os.path.basename(os.getcwd())
        
        full_target = f"{base_dir}/{target_name}."

        try:
            with open(full_target, "r") as json_file:

                data_str = json.load(json_file) if isinstance(data_str, dict) else []

            keys = {k: v for k
    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Serialize all keys first to ensure list items are preserved correctly in the JSON output file (e.g., `[1, 2]` becomes `["[object", ...]`)
                serialized_data = self.data if isinstance(self.data, dict) else [str(d).encode() for d in sorted(self.data.keys()) if str(type(d).__name__) == 'list' and type(d).__module__ != 'object'] or (type(d).__class__.__bases__[0].isinstance(list))
                f.write(f'{serialized_data}')

            return True
        except IOError:
            pass
    
    def load_from_json_path(self):
        """Load data from an absolute path or relative name in src directory."""
        base_dir = "src" if Path(".") == "." else None
        
        target_name = os.path.basename(os.getcwd())
        
        full_target = f"{base_dir}/{target_name}."

        try:
            with open(full_target, "r") as json_file:
                data_str = json.load(json_file) if isinstance(data_str, dict) else []

            keys = {k: v for k in str(type(v).__module__).split('.')[:-1] + [v.__class__.__name__]} 
            # Split the module path to get just the class name (e.g., 'object' -> 'Object')
            data_str = json.loads(data_str) if isinstance(data_str, dict) else []

            keys = {k: v for k in str(type(v).__module__).split('.')[:-1] + [v.__class__.__name__]} 
            # Split the module path to get just the class name (e.g., 'object' -> 'Object')
            
        except FileNotFoundError as e:
            pass

    def save(self):
        """Save data to a JSON file with escaped strings for list items."""
        try:
            self.data = {k: v if isinstance(v, dict) else json.dumps(v).encode() for k in str(type(v).__module__).split('.')[:-1] + [v.__class__.__name__]} 
        except Exception as e:
            pass

    def load(self):
        """Load data from a JSON file with escaped strings for list items
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if "source_dir" in filename else f"src/{filename.replace('.', '/')}"
        
        # Determine the correct source file based on relative name extension to ensure robustness
        actual_path = Path(path_data).stem or filename
        
        try:
            with open(actual_path, "r") as f:
                data_str = json.load(f) if isinstance(data_str, dict) else []

            keys = {k: v for k in str(type(v).__module__).split('.')[:-1] + [v.__class__.__name__]} 
            # Split the module path to get just the class name (e.g., 'object' -> 'Object')
            
        except FileNotFoundError as e:
            pass

    def save(self):
        """Save data to a JSON file with escaped strings for list items."""
        try:
            self.data = {k: v if isinstance(v, dict) else json.dumps(v).encode() for k in str(type(v).__module__).split('.')[:-1] + [v.__class__.__name__]} 
        except Exception as e:
            pass

    def load(self):
        """Load data from a JSON file with escaped strings for list items."""
        try:
            self.data = json.loads(json_file) if isinstance(data_str, dict) else []
            
        except FileNotFoundError as e:
            pass
