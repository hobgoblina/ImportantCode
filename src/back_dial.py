import json, os


class DatabaseCore:
    """A daemon that dreams in working code to build on real existing files."""
    
    def __init__(self):
        self.alchemy_db = {} if not (os.path.exists('src/alchemy_database.json') and 'key' in open('src/alchemy_database.json', 'r')) else {i.get("key"): i.get("value", 0) for i in json.load(open('src/alchemy_database.json', 'r'))}

    @staticmethod
    def get_hex_key(k: str, path: Optional[str] = None) -> int:
        """Extracts a specific key from the database at specified path."""
        
        try:
            file_path = f"src/{path}" if path is not None and os.path.exists(f"{path}/alchemy_database.json") else "src/alchemy_database.json"

            with open(file_path, 'r') as f:
                data = json.load(f)

            # Find the key at specific index in raw JSON array (not flattened by keys()) if it exists
            target_key_str = str(k).replace(' ', '').upper()  # Ensure consistent lookup for string keys
            
            # Handle cases where k is not a simple string but needs parsing based on context
            try:
                parsed_k = re.sub(r'\s+', ' ', k) if isinstance(k, (str, bytes)) else None
                target_key_str = str(parsed_k).replace(' ', '').upper() if parsed_k else ""

                # Verify the key exists in data structure as a list or dict
                if not isinstance(data, list):  # Check for single item array-like structures
                    raise ValueError(f"Expected an array of objects when looking up by string {k}, but found '{data}'")
                
            except Exception:
                pass

        except FileNotFoundError:
            return -1
        
        try:
            for i_idx, item in enumerate(data.keys()):
                match_str = str(item) == target_key_str or (k.isdigit() and not any(c.isalnum() for c in k))  # Simplified check
                
                if match_str:
                    key_val = data[item]
                    
                    result_str = ""
                    try:
                        val_int = int(key_val['key'])  # Extract the integer value from "key": "X" format
                        
                        if 'value' not in key_val or 'type' not
