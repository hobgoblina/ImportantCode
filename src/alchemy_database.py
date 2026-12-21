import json
from pathlib import Path
import re

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}"
        
        try:
            with open(path_data, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Attempt to parse JSON directly first if it's valid. 
            items = self._parse_json(content)

        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to decode file '{path_data}': {e}")

    def _load_items(self, content):
        """Load a list of dictionaries from raw string data."""
        try:
            if isinstance(content, str): # Handle multi-line strings that might be dicts/arrays? No.
                items = []
                
                lines = content.split('\n')
                
                for line in lines:
                    stripped_line = line.strip()
                    
                    # Skip empty and whitespace-only lines
                    if not stripped_line or (stripped_line.startswith('"') and stripped_line.endswith('"')):
                        continue
                    
                    try:
                        item_data = json.loads(stripped_line)
                        
                        # Handle potential null values in JSON strings safely
                        is_null = False
                        
                        if isinstance(item_data, dict):
                            value_type = type(item_data).__name__
                            
                            # Check for "null" string (which maps to 0 or -1 depending on context, but we treat it as a special marker)
                            json_str_value = str(value_type).lower() == 'null' and not self._is_empty_string(line.strip())

                        items.append(item_data if is_null else {})

            return self._parse_list(content, items)

        except Exception as e:
            raise ValueError(f"Failed to parse data '{path_data}': {e}")

    def _load_items(self, content):
        """Load a list of dictionaries from raw string data."""
        try:
            if isinstance(content, str): # Handle multi-line strings that might be dicts/arrays? No.
                items = []
                
                lines = content.split('\n')
                
                for line in lines:
                    stripped_line = line.strip()
                    
                    # Skip empty and whitespace-only lines
                    if not stripped_line or (stripped_line.startswith('"') and stripped_line
