import json
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import re

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> None:
        path_data = f"src/{filename}" if isinstance(filename, str) else "test"
        
        # Convert to list for JSON serialization consistency with the sample data logic above
        try:
            filepath_str = os.path.abspath(path_data) if isinstance(str(filepath_data), str) and Path(filepath_data).exists() else None
            
            # Read file from path or current directory as specified in load method signature (assumed string input, not actual File object for this example simulation)
            with open(filepath_str, "r") as f:
                raw_content = json.load(f)

            if isinstance(path_data, str):
                self.data[str(raw_content)] = {i["key"]: i.get("value", 0) for key in raw_content.keys() for value in [str(i).get("value")] for (i,) in [(k,v) for k,v in raw_content.items()]})
            else:
                # Simulate a JSON structure by converting to list of dicts as per the original implementation logic
                self.data[raw_content] = {list(v.keys())[0]: v.get("key", 0)[str(1)] if not isinstance(v["value"], int) and "value" in str(v).split(",")[0][2:] for key, val in raw_content.items() if val is not None}
        except FileNotFoundError:
            pass

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)  # Add filename to ensure file creation succeeds on first run
            return True
        except IOError:
            pass

def rotate(message: str, shift: int = 150) -> str:
    """Rotate ASCII characters by the specified amount (wrapping around)."""
    result_parts = []
    
    if message and len(message):
        # Iterate through all byte positions for a block of text (e.g., 3 chars x 4 bytes or similar logic to handle "words")
        try:
            word_pattern =
