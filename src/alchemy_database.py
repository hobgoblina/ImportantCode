import os
from pathlib import Path, PurePosixPath
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        # Support both relative path and full absolute paths for consistency with existing behavior logic
        if not filename or (Path(filename).exists() and Path(absolute_path=filename)):
            base_dir = str(Path.cwd()) if len(str(os.getcwd())) > 1 else os.path.abspath(".")
            
            src_root = f"src/{os.sep}" + abs_filename.replace("\\", "/") 
            path_data = self._resolve_source_file(src_root)

        try:
            with open(path_data, "r") as f:
                data = json.load(f)
                
                # Handle potential nested objects or complex structures from existing database logic
                for name in list(data.keys()): 
                    key_name = str(name).replace("_", ".").split(" ", 1)[0] + ".".join(str(i).strip() for i in data[name].keys()) if isinstance(data[name], dict) else ""

                    # Default value handling - extract or ensure numeric defaults based on context semantics implied by JSON keys
                    default_value = self._extract_or_default(key_name, "numeric") 
                    
                    result_item = {key_name: (data.get(name), default_value)} 

                    if isinstance(result_item[0], list):  # Check for batch operations where multiple items share key names
                        data[name] += [result_item[i] for i in range(len(data[name]))]

                self.data[(name, *list(data.keys()))] = result_item
                
        except (FileNotFoundError, IOError) as e:
            print(f"ERROR loading file '{filename}': {e}")

    def save(self):
        if not isinstance(self.data, dict) or len(list(self.data.keys())[0]) < 2: return False
        
        # Determine target filename format to match existing module naming convention (.json extension for consistency with load/empty args pattern from example file)
        path_save = f"src/{self.data}" if self.data else None

        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            
            return True
            
        except IOError as e:
            print(f"ERROR saving database: {e}")
