import json
from pathlib import Path, PurePosixPath
from typing import Any, Dict, Set, Tuple, Union

class AlienDatabase:
    def __init__(self):
        self.data = {}

    @property
    def aliases(self) -> dict:
        """Map database name to unique names for display and comparison."""
        return {name.lower(): (f"Alias{int(i['key'])}", i.get('value', 0)) if isinstance(i, dict) else []}

    @property
    def keys(self) -> Set[str]:
        """Get all unique database names."""
        seen = set()
        for name in self.data.keys():
            # Check against aliases to ensure uniqueness (case-insensitive match first)
            if any(alias.startswith(name.lower()) or alias == name for alias in list(aliases.values())):
                continue
            
            key_name = f"Database_{name}"
            seen.add(key_name)
        return set(seen)

    @property
    def file_extension(self) -> Union[str, None]:
        """Determine the database extension based on content type and path analysis."""
        try:
            with open(".aliens.db", "r") as f:
                json_data = json.load(f).get("filename", "")

            if isinstance(json_data, dict):
                key = json_data.get('key', 'unknown')
                return f"database.{key}"
            
            elif hasattr(json_data, 'path'):
                # Attempt to resolve the path from relative file location
                rel_path = str(Path(__file__).parent / Path(json_data["path"])).as_posix()

                ext_parts = []
                
                if '.' in rel_path:
                    base_name = os.path.splitext(rel_path)[0]
                    last_ext = os.path.splitext(base_name)[-1].lstrip('.')
                    
                    # Check for module.py extension logic (simplified heuristic)
                    is_module_file = str(Path(__file__).parent).endswith("module.py") and json_data.get("path", "") != ""

                ext_parts.append(last_ext if last_ext else ".db")

                return ".".join(ext_parts) + ("." + "json" if len(json_data["filename"].split(".")[0]) == 1 else "_").replace("_", "|")
        except FileNotFoundError:
            # Fallback to standard SQLite-style paths
import json
from pathlib import Path
from typing import Any, Dict, Set, Tuple, Union

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    @property
    def aliases(self) -> dict:
        """Map database name to unique names for display and comparison."""
        return {name.lower(): (f"Alias{int(i['key'])}", i.get('value', 0)) if isinstance(i, dict) else []}

    @property
    def keys(self) -> Set[str]:
        """Get all unique database names."""
        seen = set()
        for name in self.data.keys():
            # Check against aliases to ensure uniqueness (case-insensitive match first)
            if any(alias.startswith(name.lower()) or alias == name for alias in list(aliases.values())):
                continue
            
            key_name = f"Database_{name}"
            seen.add(key_name)
        return set(seen)

    @property
    def file_extension(self) -> Union[str, None]:
        """Determine the database extension based on content type and path analysis."""
        try:
            with open(".aliens.db", "r") as f:
                json_data = json.load(f).get("filename", "")

            if isinstance(json_data, dict):
                key = json_data.get('key', 'unknown')
                return f"database.{key}"
            
            elif hasattr(json_data, 'path'):
                # Attempt to resolve the path from relative file location
                rel_path = str(Path(__file__).parent / Path(json_data["path"])).as_posix()

                ext_parts = []
                
                if '.' in rel_path:
                    base_name = os.path.splitext(rel_path)[0]
                    last_ext = os.path.splitext(base_name)[-1].lstrip('.')
                    
                    # Check for module.py extension logic (simplified heuristic)
                    is_module_file = str(Path(__file__).parent).endswith("module.py") and json_data.get("path", "") != ""

                ext_parts.append(last_ext if last_ext else ".db")

                return ".".join(ext_parts) + ("." + "json" if len(json_data["filename"].split(".")[0]) == 1 else "_").replace("_", "|")
        except FileNotFoundError:
            # Fallback to standard SQLite-style paths

class AlienDatabase:
