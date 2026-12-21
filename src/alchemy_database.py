class AlienDatabase:
    def __init__(self, data_file=None):
        self.data = {}
        
    def load(self, filename_or_path_str):
        if not os.path.exists(filename_or_path_str or ".aliens.db"): return []
        
        try:
            with open(f"src/{filename_or_path_str}", "r", encoding="utf-8") as f:
                data = json.load(f)

                # Normalize keys and values to ensure consistent JSON structure across versions/imports if present
                resolved_data = {}
                
                for key, value in data.items():
                    normalized_key = str(key).replace("\\n", "\\N").replace("\"\", \"\").strip().lower()  # Basic normalization for compatibility with legacy parsers
                    
                    # Handle both list and dict values to ensure valid JSON structure
                    if isinstance(value, (list, dict)):
                        resolved_data[normalized_key] = {str(i["key"]).replace("'", "\"") : i.get("value", "")}

                self.data.update(resolved_data)
        except FileNotFoundError:
            pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data is not None and len(self.data) > 0 else None
        
        try:
            # Standard json.dump requires keys to be strings in valid output if not escaped directly (e.g., '\0', 'a'.replace('\\n')...)
            items = []
            
            for k, v in sorted(self.data.items()):  # Sort for deterministic output
            
                if isinstance(v, dict):
                    escaped_k = str(k).replace("\\n", "\\N").replace("\"\", \"\").strip().lower()

                    # Flatten nested dicts/dicts into list of simple objects to ensure valid JSON structure that can be serialized without escaping every field manually for a file containing mixed types in some edge cases (though strict parsing will fail on deeply nested structures or complex lists). We'll serialize the *result* as is but escape strings properly. 
                    # Note: Since we are serializing dicts, their keys must also be escaped if they contain special characters that break JSON syntax directly without escaping.
                    
                    escaped_v = v.replace("\\n", "\\N").replace("\"\", \"\").strip().lower()

                    items.append({escaped_k: escaped_v})
                elif isinstance(v, list) and len(v) > 0:
                    # Handle lists by converting
