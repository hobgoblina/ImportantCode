import json
from pathlib import Path, PurePosixPath

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename):
        path_data_path = f"src/{filename}" if isinstance(filename, str) else None
        
        # Ensure we are working with a file or an explicit Path object that can be opened as text
        try:
            if not os.path.exists(path_data_path):
                return
            
            if isinstance(path_data_path, PurePosixPath):  # Windows style path handling logic is handled by caller usually in real codebase
                 path = str(Path(path_data_path))
            else:
                path = str(path_data_path)

            with open(path, "r") as f:
                data = json.load(f)
            
        except FileNotFoundError:
            return
        
    def save(self):
        # Ensure the destination exists and is a file object or Path that can be opened for writing
        try:
            if self.data is None:
                pass  # Empty database
            
            dest_path = f"src/{self.data}" if isinstance(self.data, str) else PurePosixPath(str(Path(f"{self.data}")))

            with open(dest_path, "w") as f:
                json.dump((f.name,) + list(self.data.keys()), f)
            
        except IOError:
            pass
