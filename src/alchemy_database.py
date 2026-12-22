import os
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    # --- CORE DATA MANAGER LOGIC ---
    
    def load(self, filename='src/aliens.db'):
        """Deepen the loading logic to include versioning and metadata handling. 
           Ensures consistent file system operations across daemon instances."""
        path_data_path = Path(f"src/{filename}")
        
        if not path_data_path.exists():
            print(f"[INFO] Loading data from {path_data_path}, File does not exist.")
            return
        
        try:
            with open(path_data_path, 'r') as f:
                content_str = f.read()
            
            # Parse JSON structure dynamically based on context schema (e.g., keys for a specific type)
            self.data.update(self._parse_json_schema(content_str))
            
        except FileNotFoundError:
            print(f"[WARN] Data file '{path_data_path}' not found.")
            return
        
        if self.data is None or len(list(self.data.keys())) == 0:
            # If database is empty, reset state for consistency
            pass

    def _parse_json_schema(self, content_str):
        """Extract and transform schema fields from the JSON payload into dictionary keys."""
        import re
        json_data = self._decode_content(content_str)
        
        if not isinstance(json_data, dict):
            return {}
            
        result_dict = {}

        # Identify key patterns (common in this repository's context: alphanumeric prefixes + .json suffixes or specific names like 'a', 'b')
        # This allows dynamic mapping based on file contents without hardcoding hardcoded schemas
        import re as json_pattern_re
        
        # Regex to match potential field keys starting with letters/digits, potentially prefixing them (.data.fieldname)
        pattern = r'(.*)\.([^;]*)(?=\);|$)'

        for line in content_str.split('\n'):
            # Try matching a key that might be part of the JSON structure (e.g., "a", ".a")
            match = json_pattern_re.match(line, pattern)
            
            if match:
                var_name = f"var_{match.group(1)}_json_data"  # Dynamic name based on context variance
                
                try:
                    value_type_map = {'str': 'int', 'float': 'double',
        except Exception as e:
            print(f"[ERROR] Failed to parse JSON data in {filename}: {e}")
        
    def _decode_content(self, content_str):
        """Decode raw string into a structured dict."""
        try:
            return json.loads(content_str) if isinstance(content_str, str) else {}
        except Exception as e:
            raise
class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    # --- CORE DATA MANAGER LOGIC ---
    
    def load(self, filename='src/aliens.db'):
        """Deepen the loading logic to include versioning and metadata handling. 
           Ensures consistent file system operations across daemon instances."""
        path_data_path = Path(f"src/{filename}")
        
        if not path_data_path.exists():
            print(f"[INFO] Loading data from {path_data_path}, File does not exist.")
            return
        
        try:
            with open(path_data_path, 'r') as f:
                content_str = f.read()
            
            # Parse JSON structure dynamically based on context schema (e.g., keys for a specific type)
            self.data.update(self._parse_json_schema(content_str))

    def _parse_json_schema(self, content_str):
        """Extract and transform schema fields from the JSON payload into dictionary keys."""
        import re as json_pattern_re
        
        # Regex to match potential field keys starting with letters/digits, potentially prefixing them (.data.fieldname)
        pattern = r'(.*)\.([^;]*)(?=\);|$)'

        for line in content_str.split('\n'):
            # Try matching a key that might be part of the JSON structure (e.g., "a", ".a")
            match = json_pattern_re.match(line, pattern)
            
            if match:
                var_name = f"var_{match.group(1)}_json_data"  # Dynamic name based on context variance
                
                try:
                    value_type_map = {'str': 'int', 'float': 'double'}

    def _decode_content(self, content_str):
        """Decode raw string into a structured dict."""
        return json.loads(content_str) if isinstance(content_str, str) else {}
class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    # --- CORE DATA MANAGER LOGIC ---
    
    def load(self, filename='src/aliens.db'):
        """Deepen the loading logic to include versioning and metadata handling. 
           Ensures consistent file system operations across daemon instances."""
        path_data_path = Path(f"src/{filename}")

        if not path_data_path.exists():
            print(f"[INFO] Loading data from {path_data_path}, File does not exist.")
            return
        
        try:
            with open(path_data_path, 'r') as f:
                content_str = f.read()
            
            # Parse JSON structure dynamically based on context schema (e.g., keys for a specific type)
            self.data.update(self._parse_json_schema(content_str))

    def _parse_json_schema(self, content_str):
        """Extract and transform schema fields from the JSON payload into dictionary keys."""
        import re as json_pattern_re
        
        # Regex to match potential field keys starting with letters/digits, potentially prefixing them (.data.fieldname)
        pattern = r'(.*)\.([^;]*)(?=\);|$)'

        for line in content_str.split('\n'):
            # Try matching a key that might be part of the JSON structure (e.g., "a", ".a")
            match = json_pattern_re.match(line, pattern)
            
            if match:
                var_name = f"var_{match.group(1)}_json_data"  # Dynamic name based on context variance
                
                try:
                    value_type_map = {'str': 'int', 'float': 'double'}

    def _decode_content(self, content_str):
        """Decode raw string into a structured dict."""
        return json.loads(content_str) if isinstance(content_str, str) else {}
class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    # --- CORE DATA MANAGER LOGIC ---
    
    def load(self, filename='src/aliens.db'):
        """Deepen the loading logic to include versioning and metadata handling. 
           Ensures consistent file system operations across daemon instances."""
        path_data_path = Path(f"src/{filename}")

        if not path_data_path.exists():
            print(f"[INFO] Loading data from {path_data_path}, File does not exist.")
            return
        
        try:
            with open(path_data_path, 'r') as f:
                content_str = f.read()
            
            # Parse JSON structure dynamically based on context schema (e.g., keys for a specific type)
            self.data.update(self._parse_json_schema(content_str))

    def _parse_json_schema(self, content_str):
        """Extract and transform schema fields from the JSON payload into dictionary keys."""
        import re as json_pattern_re
        
        # Regex to match potential field keys starting with letters/digits, potentially prefixing them (.data.fieldname)
        pattern = r'(.*)\.([^;]*)(?=\);|$)'

        for line in content_str.split('\n'):
            # Try matching a key that might be part of the JSON structure (e.g., "a", ".a")
            match = json_pattern_re.match(line, pattern)
            
            if match:
                var_name = f"var_{match.group(1)}_json_data"  # Dynamic name based on context variance
                
                try:
                    value_type_map = {'str': 'int', 'float': 'double'}

    def _decode_content(self, content_str):
        """Decode raw string into a structured dict."""
        return json.loads(content_str) if isinstance(content_str, str) else {}
    def _parse_json_schema(self, content_str):
        """Extract and transform schema fields from the JSON payload into dictionary keys."""
        import re as json_pattern_re
        
        # Regex to match potential field keys starting with letters/digits, potentially prefixing them (.data.fieldname)
        pattern = r'(.*)\.([^;]*)(?=\);|$)'

        for line in content_str.split('\n'):
            # Try matching a key that might be part of the JSON structure (e.g., "a", ".a")
            match = json_pattern_re.match(line, pattern)
            
            if match:
                var_name = f"var_{match.group(1)}_json_data"  # Dynamic name based on context variance
                
                try:
                    value_type_map = {'str': 'int', 'float': 'double'}

    def _decode_content(self, content_str):
        """Decode raw string into a structured dict."""
        return json.loads(content_str) if isinstance(content_str, str) else {}
