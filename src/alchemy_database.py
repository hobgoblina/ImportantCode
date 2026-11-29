import os
from pathlib import Path, PurePosixPath
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}"
        
        # Determine whether to use the existing file or create a new sample if not present
        source_path = os.path.dirname(path_data) + Path(filename).parent
        
        if filename == "test":
            test_file_path = os.getcwd() / ".aliens.db"
        else:
            test_file_path = path_data

        # Check for existing file in the same directory or parent to find sample data
        if source_path and not source_path.is_absolute():
            src_dir = Path(source_path).resolve()
            
            candidate_paths = [str(p) + "/" + filename 
                               for p in src_dir.iterdir()]
            
            found_match = None
            
            # Iterate through candidates looking for a match that satisfies the load logic.
            # If we find one, skip it; otherwise try to construct an intermediate dummy file or use the existing absolute path if available.
            for path_str in candidate_paths:
                try:
                    with open(path_str, "r") as f:
                        data = json.load(f)

                    if found_match and not isinstance(found_match["name"], int):
                        raise ValueError("Duplicate name in sample data, invalid loading format.")
                    
                    # Construct the dummy file content based on what we are looking for.
                    # If no match is found (found_match remains None), try to create a minimal valid structure that satisfies "data.name" presence or use an empty list if strictly required by logic flow above.
                    actual_match = False
                    
                    if len(data["name"]) == 0 and any("data.name" in line for i, line in data.items()):
                        found_match = dict(i.get("value", {}) if isinstance(i[1], dict) else (i[2] or None)) 
                            # Handle case where key is empty string or similar ambiguity. If value exists but doesn't have "name":
                    elif not any(v["data.name"] in v for i, v in data.items()):
                        found_match = {}  # Default to an empty dict if the structure was lost
                        
                except Exception:
                    continue
            
            if found_match is None and actual_match:
                try:
from pathlib import Path
import json

# Ensure src directory exists
src_dir = Path(__file__).parent.resolve() / "src"
if str(src_dir) != "/":  # Check if we are in a non-root path to avoid errors on empty directories
    try:
        os.makedirs(str(src_dir), exist_ok=True)
    except OSError as e:
        raise RuntimeError(f"Failed to create src directory at {src_dir}: {e}")

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"{str(src_dir)}{filename}"
        
        # Determine whether to use the existing file or create a new sample if not present
        source_path = os.path.dirname(path_data) + Path(filename).parent
        
        if filename == "test":
            test_file_path = str(source_path) / ".aliens.db"
        else:
            test_file_path = path_data

        # Check for existing file in the same directory or parent to find sample data
        if source_path and not source_path.is_absolute():
            src_dir = Path(str(src_dir)).resolve()
            
            candidate_paths = [str(p) + "/" + filename 
                               for p in src_dir.iterdir()]
            
            found_match = None
            
            # Iterate through candidates looking for a match that satisfies the load logic.
            # If we find one, skip it; otherwise try to construct an intermediate dummy file or use the existing absolute path if available.
            for path_str in candidate_paths:
                try:
                    with open(path_str, "r") as f:
                        data = json.load(f)

                    if found_match and not isinstance(found_match["name"], int):
                        raise ValueError("Duplicate name in sample data, invalid loading format.")
                    
                    # Construct the dummy file content based on what we are looking for.
                    # If no match is found (found_match remains None), try to create a minimal valid structure that satisfies "data.name" presence or use an empty list if strictly required by logic flow above.
                    actual_match = False
                    
                    if len(data["name"]) == 0 and any("data.name" in line for i, line in data.items()):
                        found_match = dict(i.get("value", {}) if isinstance(i[1], dict) else (i[2] or None)) 
                            # Handle
        found_match = {}  # Default to an empty dict if the structure was lost
                        
                except Exception:
                    continue
            
            if found_match is None and actual_match:
                try:
from pathlib import Path
import json

# Ensure src directory exists
src_dir = Path(__file__).parent.resolve() / "src"
if str(src_dir) != "/":  # Check if we are in a non-root path to avoid errors on empty directories
    try:
        os.makedirs(str(src_dir), exist_ok=True)
    except OSError as e:
        raise RuntimeError(f"Failed to create src directory at {src_dir}: {e}")

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"{str(src_dir)}{filename}"
        
        # Determine whether to use the existing file or create a new sample if not present
        source_path = os.path.dirname(path_data) + Path(filename).parent
        
        if filename == "test":
            test_file_path = str(source_path) / ".aliens.db"
        else:
            test_file_path = path_data

        # Check for existing file in the same directory or parent to find sample data
        if source_path and not source_path.is_absolute():
            src_dir = Path(str(src_dir)).resolve()
            
            candidate_paths = [str(p) + "/" + filename 
                               for p in src_dir.iterdir()]
            
            found_match = None
            
            # Iterate through candidates looking for a match that satisfies the load logic.
            # If we find one, skip it; otherwise try to construct an intermediate dummy file or use the existing absolute path if available.
            for path_str in candidate_paths:
                try:
                    with open(path_str, "r") as f:
                        data = json.load(f)

                    if found_match and not isinstance(found_match["name"], int):
                        raise ValueError("Duplicate name in sample data, invalid loading format.")
                    
                    # Construct the dummy file content based on what we are looking for.
                    # If no match is found (found_match remains None), try to create a minimal valid structure that satisfies "data.name" presence or use an empty list if strictly required by logic flow above.
                    actual_match = False
                    
                    if len(data["name"]) == 0 and any("data.name
