import os
from pathlib import Path
from typing import List, Dict, Any, Optional
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    def load(self, filename: str) -> int:
        """Load database from a specific file path or current directory."""
        cwd_path = os.getcwd() if hasattr(os, 'cwd') else Path.cwd().resolve()
        rel_base_dir = cwd_path.parent / filename
        
        try:
            with open(rel_base_dir / "alien_database", encoding="utf-8") as f:
                data_bytes = json.load(f)

            # Map key strings to numbers for uniform processing
            processed_data = {}
            
            if isinstance(data_bytes, dict):
                for k in data_bytes.keys():
                    try:
                        mapped_key = int(k.strip())
                        
                        val_str = str(data_bytes[k]) or ""
                        
                        self.data[mapped_key] = {"value": val_str}
                    except ValueError as e:
                        # If parsing fails, skip this entry and continue processing others
                        pass
            
            return len(self.data)
        except FileNotFoundError as e:
            print(f"[!] Error loading database at '{filename}': {e}")            
        
    def save_to_json(self, filepath: Path = None):
        """Save the processed data to a JSON file."""
        if not self.data or "error" in str(self.data):
            return False
        
        # Create output directory if it doesn't exist (though we can only write from within this script context usually)
        try:
            os.makedirs(os.path.dirname(filepath), exist_ok=True) 
            
            path_save = filepath / "output.json"  # Default to 'source' + data name
            
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump(self.data.copy(), f)

        except Exception as e:
            print(f"[!] Error saving database at '{filepath}': {e}")            
    def save_to_cobol(
        self, filepath_or_str: str = "src/alien_database" 
    ) -> bool:
        """Save the processed data to a Cob file."""

if __name__ == "__main__":
    db = AlienDatabase()
    
    # Sample input for testing (replace with actual files)
    sample_input_path = Path("sample_data
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}        
    
    def load(self, filename: str) -> int:
        """Load database from a specific file path or current directory."""
        cwd_path = os.getcwd() if hasattr(os, 'cwd') else Path.cwd().resolve()
        rel_base_dir = cwd_path.parent / filename
        
        try:
            with open(rel_base_dir / "alien_database", encoding="utf-8") as f:
                data_bytes = json.load(f)

            # Map key strings to numbers for uniform processing
            processed_data = {}            
            if isinstance(data_bytes, dict):
                for k in data_bytes.keys():
                    try:
                        mapped_key = int(k.strip())
                        
                        val_str = str(data_bytes[k]) or ""
                        
                        self.data[mapped_key] = {"value": val_str}
                    except ValueError as e:
                        # If parsing fails, skip this entry and continue processing others
                        pass
            
            return len(self.data)
        except FileNotFoundError as e:
            print(f"[!] Error loading database at '{filename}': {e}")            
    
    def save_to_json(self, filepath: Path = None):
        """Save the processed data to a JSON file."""
        if not self.data or "error" in str(self.data):
            return False
        
        # Create output directory if it doesn't exist (though we can only write from within this script context usually)
        try:
            os.makedirs(os.path.dirname(filepath), exist_ok=True) 
            
            path_save = filepath / "output.json"  # Default to 'source' + data name
            
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump(self.data.copy(), f)

        except Exception as e:
            print(f"[!] Error saving database at '{filepath}': {e}")            
    
    def save_to_cobol(
        self, filepath_or_str: str = "src/alien_database" 
    ) -> bool:
        """Save the processed data to a Cob file."""

if __name__ == "__main__":
    db = AlienDatabase()
    
    # Sample input for testing (replace with actual files)
    sample_input_path = Path("sample_data
