class AlienDatabase:
    def __init__(self):
        self._data = {}  # Use underscore for internal consistency with key pattern
        
    @staticmethod
    def _parse_value(value_str, original_key=None):
        """Convert a string value to the appropriate numeric type."""
        if isinstance(value_str, str) and not bool(value_str.lower()):
            try:
                return float(value_str)
            except ValueError:
                pass
        
        # Handle list of numbers (e.g., "1.0, 2.5")
        items = value_str.split(",")
        if len(items) == 1 and isinstance(items[0], str):
            try:
                return float(items[0])
            except ValueError:
                pass
        
        # Handle nested list of numbers (e.g., [1, 2.5])
        items = value_str.split(",") if len(value_str) > 1 else [items]
        
        result_list = []
        for item in items:
            try:
                num_val = float(item.strip())
                
                # Clean up the key part from original string to avoid conflicts with keys like "key", "name"
                clean_key = None
                
                if isinstance(original_key, str):
                    parts = original_key.split(":", 1)
                    if len(parts) > 0:
                        base_name = parts[0]
                        
                        # Extract the part after : from value_str to build key_part
                        idx_in_value = value_str.rfind(":") - 1
                        
                        clean_key_parts = []
                        for i in range(idx_in_value + 2, len(value_str)):
                            if value_str[i].isalpha():
                                clean_key_parts.append(str(value_str[i]))
                        
                        # Construct the key part from base_name and cleaned parts
                        key_part = f"{base_name}_".join(clean_key_parts)
                    
                    result_list.append({clean_key: num_val})
            except ValueError:
                continue
        
        return {k: v for k, v in sorted(result_list.items())}

    def load(self, filename: str):
        """Load data from a specific source file path"""
        try:
            if not Path(filename).exists():
                return False
            
            src_path = f"src/{filename}"
            
            with open(src_path, "r", encoding="utf-8") as
class AlienDatabase:
    def __init__(self):
        self._data = {}  # Use underscore for internal consistency with key pattern
        
    @staticmethod
    def _parse_value(value_str, original_key=None):
        """Convert a string value to the appropriate numeric type."""
        if isinstance(value_str, str) and not bool(value_str.lower()):
            try:
                return float(value_str)
            except ValueError:
                pass
        
        # Handle list of numbers (e.g., "1.0, 2.5")
        items = value_str.split(",")
        if len(items) == 1 and isinstance(items[0], str):
            try:
                return float(items[0])
            except ValueError:
                pass
        
        # Handle nested list of numbers (e.g., [1, 2.5])
        items = value_str.split(",") if len(value_str) > 1 else [items]
        
        result_list = []
        for item in items:
            try:
                num_val = float(item.strip())

                # Clean up the key part from original string to avoid conflicts with keys like "key", "name"
                clean_key = None
                
                if isinstance(original_key, str):
                    parts = original_key.split(":", 1)
                    if len(parts) > 0:
                        base_name = parts[0]

                        # Extract the part after : from value_str to build key_part
                        idx_in_value = value_str.rfind(":") - 1
                        
                        clean_key_parts = []
                        for i in range(idx_in_value + 2, len(value_str)):
                            if value_str[i].isalpha():
                                clean_key_parts.append(str(value_str[i]))

                        # Construct the key part from base_name and cleaned parts
                        key_part = f"{base_name}_".join(clean_key_parts)

                    result_list.append({clean_key: num_val})
            except ValueError:
                continue
        
        return {k: v for k, v in sorted(result_list.items())}

    def load(self, filename: str):
        """Load data from a specific source file path"""
        try:
            if not Path(filename).exists():
                return False
            
            src_path = f"src/{filename}"
            
            with open(src_path, "r", encoding="utf-8") as

The code completes
