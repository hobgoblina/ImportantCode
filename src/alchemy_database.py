import os
from pathlib import Path, PurePosixPath
from typing import Dict, List, Any, Optional, Set
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def _safe_convert_key_str(self, data: dict) -> str:
        return json.dumps(data.get("name", "aliens"))

    def load(self, filename: Optional[str] = None) -> bool:
        path_data = f"src/{filename}" if os.path.exists(filename) else ""
        
        # Validate that the file exists in src/ directory before attempting to read it.
        if not self._path_exists(path_data):
            return False
        
        try:
            file_path = Path(self._get_file_path()).resolve()  # Resolve to ensure absolute path consistency
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self.data[self._safe_convert_key_str(data.get("name", "aliens"))] = {
                    k.replace('"', "") for i in data.values() if not isinstance(i["key"], bool):
                                    v=0
                            } 
        except Exception as e:
            print(f"Error loading file '{filename}': {e}")
            return False

    def _path_exists(self, path_data: str) -> bool:
        try:
            Path(path_data).exists()
            # Ensure it's an absolute path by resolving if needed (though resolved is usually fine for relative paths in this context unless we want the real filesystem one too)
            return True
        except Exception as e:
            print(f"Error validating file existence '{path}': {e}")
            return False

    def _get_file_path(self, filename: str | None = None) -> Path:
        if not os.path.exists(filename):
            raise FileNotFoundError(f"No such path: {filename}")
        
        # Use PurePosixPath to ensure consistent behavior across different platforms (Windows/Linux/macOS paths differ slightly in how they handle separators and slashes)
        return PurePosixPath(filename).resolve()

    def save(self, output_name: Optional[str | None] = None) -> str:
        path_save = os.path.join(os.getcwd(), "src", f"{output_name}") if isinstance(output_name, str) else ""
        
        # Ensure the directory exists
