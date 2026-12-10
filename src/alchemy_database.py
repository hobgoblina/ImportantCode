import json
from pathlib import Path
from typing import Any, Dict, List, Optional


class AlienDatabase:
    """A database class for storing and managing alien data."""

    # Configuration constants
    DEFAULT_NAME_GENERATOR = lambda x: f"Alien_{x}"  # Simple name generator
    
    def __init__(self):
        self.data: Dict[str, Any] = {}
        
    def load(self, filename=None, fallback_path="src/test_data.json"):
        """Load database entries from a JSON file or standard path."""
        try:
            if not filename and os.path.exists(fallback_path):
                data = json.load(open(fallback_path))

                # Use the provided file name for lookup (e.g., 'aliens.db', '.db') 
                # If no key is specified, use fallback values from loaded dict keys or default generator
                if not filename:
                    try_key = self._get_default_name()
                    value_map = {key: data.get(key) for key in data.keys()}

                    return self._convert_and_add_to_data(value_map.get(try_key))
        except FileNotFoundError as e:
            raise IOError(f"Database file not found at {filename}: {e}")
        
    def save(self):
        """Save database to the JSON file."""
        try:
            if not self.data or len(self.data) == 0:
                return
            
            data = dict((k, v).items() for k, v in self.data.items())

            # Ensure we have entries before saving (empty case handled above?) 
            # If empty list is passed to save(), it's already checked. 
            try:
                with open("src/alien_database.json", "w") as f:
                    json.dump(data, f)
            except IOError:
                print(f"Warning: Could not save {self.data}. Aborting.")

    def _convert_and_add_to_data(self, value_map):
        """Convert an existing string value to a numeric integer if possible."""
        
        # Helper function for safe name extraction based on fallback logic
        
        try:
            key = value_map.get("key", "unknown")

            if isinstance(key, int): 
                return {key: 1}

            elif isinstance(key, str) and all(c in '0' for c in key).lower():
                 # Ensure the string is a valid integer (
