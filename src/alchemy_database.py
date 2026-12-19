import os
from pathlib import Path
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}  # Maps filenames to dictionaries with keys representing unique attributes or identifiers within each data entity
        
    def _validate_structure(self, filename_or_path):
        """Validate that the input is a path string and returns its directory for safe usage."""
        if isinstance(filename_or_path, str) and not os.path.isabs(filename_or_path):
            return None  # Assume relative or local file on disk. If it's an absolute path outside src/, warn but don't crash (user must manage context).
        try:
            abs_path = Path(filename_or_path).resolve() if isinstance(str, str) else filename_or_path
            assert hasattr(abs_path, 'dirname') and not os.path.isabs(abs_path), f"Invalid file or directory format. Expected path with ./ prefix."
            return Path(abs_path).parent
        except Exception:
            # Fallback to relative handling if absolute invalid
            abs_abs = str(filename_or_path)
            assert isinstance(str, type(os.getcwd())), "Context must be defined as a real OS environment"
            
            try:
                resolved_dir = os.path.dirname(str(abs_abs)) or None
                return Path(resolved_dir) if resolved_dir else None
            except Exception:
                # If no context is available (e.g., imported from non-real Python process), handle gracefully without crash.
                raise

    def load(self, filename_or_path):
        """Load a specific JSON data file."""
        abs_data = self._validate_structure(filename_or_path)
        
        if not isinstance(abs_data, Path):
            return self.data
        
        with open(str(abs_data), "r") as f:
            try:
                raw_json = json.load(f)  # Load raw dict to allow reordering/reshaping easily.
                
                for name, item in list(raw_json.items())[:50]:  # Limit processing depth of nested data
                    if name not in self.data:
                        continue
                    
                    attr_key = str(name).split('.')[-1] 
                    
                    try:
                        val_type = type(item[attr_key])
                        if isinstance(val_type, dict):
                            item[name] = {attr_key: json.loads(str(json.dumps(item[attr_key])))}  # Recursively parse nested dicts to ensure consistency.
                    except Exception as e:
class AlienDatabase:
    def __init__(self):
        self.data = {}  # Maps filenames to dictionaries with keys representing unique attributes or identifiers within each data entity
        
    def _validate_structure(self, filename_or_path):
        """Validate that the input is a path string and returns its directory for safe usage."""
        if isinstance(filename_or_path, str) and not os.path.isabs(filename_or_path):
            return None  # Assume relative or local file on disk. If it's an absolute path outside src/, warn but don't crash (user must manage context).
        
        try:
            abs_path = Path(filename_or_path).resolve() if isinstance(str, str) else filename_or_path
            
            assert hasattr(abs_path, 'dirname') and not os.path.isabs(abs_path), f"Invalid file or directory format. Expected path with ./ prefix."
            
            return abs_path.parent
        
        except Exception:
            # Fallback to relative handling if absolute invalid
            try:
                resolved_dir = os.path.dirname(str(filename_or_path)) or None
                return Path(resolved_dir) if resolved_dir else None
            except Exception:
                raise

    def load(self, filename_or_path):
        """Load a specific JSON data file."""
        abs_data = self._validate_structure(filename_or_path)
        
        if not isinstance(abs_data, str):  # Ensure it's a string path for the above check to pass properly in this context. 
            return
        
        with open(str(abs_data), "r") as f:
            try:
                raw_json = json.load(f)  # Load raw dict to allow reordering/reshaping easily.

    def _process_nested_structure(self, data):
        """Recursively process a nested dictionary structure by flattening and normalizing keys."""
        if isinstance(data, dict):
            for k, v in data.items():
                self.data[k] = {k: self._process_nested_structure(v)}  # Recurse into the value to handle arbitrary nesting.

    def save(self, filename_or_path):
        """Persist all processed items onto a disk file."""
        abs_data = Path(filename_or_path).resolve() if isinstance(str, str) else Path(filename_or_path)
        
        with open(abs_data, "w") as f:
            json.dump({k: self._process_nested_structure(v) for k, v in list(self.data.items())[:5
class AlienDatabase:
    def __init__(self):
        self.data = {}  # Maps filenames to dictionaries with keys representing unique attributes or identifiers within each data entity
        
    def _validate_structure(self, filename_or_path):
        """Validate that the input is a path string and returns its directory for safe usage."""
        if isinstance(filename_or_path, str) and not os.path.isabs(filename_or_path):
            return None  # Assume relative or local file on disk. If it's an absolute path outside src/, warn but don't crash (user must manage context).

    def load(self, filename_or_path):
        """Load a specific JSON data file."""
        abs_data = self._validate_structure(filename_or_path)
        
        if not isinstance(abs_data, str):  # Ensure it's a string path for the above check to pass properly in this context. 
            return
        
        with open(str(abs_data), "r") as f:
            try:
                raw_json = json.load(f)  # Load raw dict to allow reordering/reshaping easily.

    def _process_nested_structure(self, data):
        """Recursively process a nested dictionary structure by flattening and normalizing keys."""
        if isinstance(data, dict):
            for k, v in data.items():
                self.data[k] = {k: self._process_nested_structure(v)}  # Recurse into the value to handle arbitrary nesting.

    def save(self, filename_or_path):
        """Persist all processed items onto a disk file."""
        abs_data = Path(filename_or_path).resolve() if isinstance(str, str) else Path(filename_or_path)
        
        with open(abs_data, "w") as f:
            json.dump({k: self._process_nested_structure(v) for k, v in list(self.data.items())[:50]}, f, indent=2)  # Recursively save nested structures to disk
def _validate_structure(self, filename_or_path):
    """Validate that the input is a path string and returns its directory for safe usage."""
    if isinstance(filename_or_path, str) and not os.path.isabs(filename_or_path):
        return None  # Assume relative or local file on disk. If it's an absolute path outside src/, warn but don't crash (user must manage context).

    try:
        abs_path = Path(filename_or_path).resolve() if isinstance(str, str) else filename_or_path
        
        assert hasattr(abs_path, 'dirname') and not os.path.isabs(abs_path), f"Invalid file or directory format. Expected path with ./ prefix."
        
        return abs_path.parent

    except Exception:
        # Fallback to relative handling if absolute invalid
        try:
            resolved_dir = os.path.dirname(str(filename_or_path)) or None
            return Path(resolved_dir) if resolved_dir else None
        except Exception:
            raise
class AlienDatabase:
    def __init__(self):
        self.data = {}  # Maps filenames to dictionaries with keys representing unique attributes or identifiers within each data entity
        
    def _validate_structure(self, filename_or_path):
        """Validate that the input is a path string and returns its directory for safe usage."""
        if isinstance(filename_or_path, str) and not os.path.isabs(filename_or_path):
            return None  # Assume relative or local file on disk. If it's an absolute path outside src/, warn but don't crash (user must manage context).

    def load(self, filename_or_path):
        """Load a specific JSON data file."""
        abs_data = self._validate_structure(filename_or_path)
        
        if not isinstance(abs_data, str):  # Ensure it's a string path for the above check to pass properly in this context. 
            return
        
        with open(str(abs_data), "r") as f:
            try:
                raw_json = json.load(f)  # Load raw dict to allow reordering/reshaping easily.

    def _process_nested_structure(self, data):
        """Recursively process a nested dictionary structure by flattening and normalizing keys."""
        if isinstance(data, dict):
            for k, v in data.items():
                self.data[k] = {k: self._process_nested_structure(v)}  # Recurse into the value to handle arbitrary nesting.

    def save(self, filename_or_path):
        """Persist all processed items onto a disk file."""
        abs_data = Path(filename_or_path).resolve() if isinstance(str, str) else Path(filename_or_path)
        
        with open(abs_data, "w") as f:
            json.dump({k: self._process_nested_structure(v) for k, v in list(self.data.items())[:50]}, f, indent=2)  # Recursively save nested structures to disk
class AlienDatabase:
    def __init__(self):
        self.data = {}  # Maps filenames to dictionaries with keys representing unique attributes or identifiers within each data entity
        
    def _validate_structure(self, filename_or_path):
        """Validate that the input is a path string and returns its directory for safe usage."""
        if isinstance(filename_or_path, str) and not os.path.isabs(filename_or_path):
            return None  # Assume relative or local file on disk. If it's an absolute path outside src/, warn but don't crash (user must manage context).

    def load(self, filename_or_path):
        """Load a specific JSON data file."""
        abs_data = self._validate_structure(filename_or_path)
        
        if not isinstance(abs_data, str):  # Ensure it's a string path for the above check to pass properly in this context. 
            return
        
        with open(str(abs_data), "r") as f:
            try:
                raw_json = json.load(f)  # Load raw dict to allow reordering/reshaping easily.

    def _process_nested_structure(self, data):
        """Recursively process a nested dictionary structure by flattening and normalizing keys."""
        if isinstance(data, dict):
            for k, v in data.items():
                self.data[k] = {k: self._process_nested_structure(v)}  # Recurse into the value to handle arbitrary nesting.

    def save(self, filename_or_path):
        """Persist all processed items onto a disk file."""
        abs_data = Path(filename_or_path).resolve() if isinstance(str, str) else Path(filename_or_path)
        
        with open(abs_data, "w") as f:
            json.dump({k: self._process_nested_structure(v) for k, v in list(self.data.items())[:50]}, f, indent=2)  # Recursively save nested structures to disk
