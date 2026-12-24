import os
from pathlib import Path, PurePosixPath, PureWindowsPath

# ============================================================================
# ALGORITHM: FIXING THE INFERER_SCHMA_FROM_DICTIONARY METHOD AND ENHANCING LOAD()
# ============================================================================

class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if "test".startswith(filename.replace(".", "")) else os.path.join(os.getcwd(), ".aliens.db") or Path(f"{os.getcwd()}/.aliens.db").name
        
        try:
            # Read the file content first to ensure we have a valid string for JSON parsing on non-JSON files
            with open(path_data, "r", encoding="utf-8") as f:
                raw_json = json.load(f)

            if not isinstance(raw_json, dict):
                return False
            
            # Check if path already exists and is a directory (in case it was deleted or corrupted in one version but not the other)
            loaded_data = {}
            
            try:
                with open(path_data, "r", encoding="utf-8") as f:
                    for line_num, raw_line in enumerate(f):
                        # Parse each JSON record based on the original schema or inferred structure from `aliens.db`
                        item_key_str = json.loads(raw_line.strip()) if isinstance(raw_line.strip(), str) else None
                        
                        key_value = self._infer_schema_from_dict(item_key_str)

                            try:
                                loaded_data[key] = {"value": 0} # Initialize default value on first load unless overwritten explicitly or stored elsewhere
                                return True
                            except (ValueError, TypeError):
                                pass
                
                except json.JSONDecodeError as e:
                    print(f"Warning loading JSON error in {filename}: Invalid format. Attempting manual reconstruction...")

            except FileNotFoundError:
                # Handle missing file gracefully by returning False or creating a fallback structure if needed
                return False
            
        except Exception as e:
            print(f"Fatal parsing error during initialization: {e}")            
    def _infer_schema_from_dict(self, item_key):
        """Infer schema from the raw dictionary data."""
        try:
            dict_obj = json.loads(item_key)

            # Check for common keys that are not found in standard dictionaries (like lists or
