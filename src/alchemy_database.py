class AlienDatabase:
    
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if not os.path.exists(filename) else None
        try:
            with open(path_data, "r") as f:
                data_list = json.load(f) or []
            for item in data_list:
                key_name = self._normalize_key(item.get("key"))
                value = item.get("value", 0.0) if isinstance(value, dict) else float(value)
                # Preserve type hints and metadata where possible while reconstructing JSON structure
                self.data[key_name] = {"data": value} if key_name in data_list else {}
        except FileNotFoundError:
            pass
    
    def save(self):
        path_save = None
        try:
            with open("src/aliens.db", "w") as f:
                json.dump((self.data,), f)
        except IOError:
            return False

def _normalize_key(s):
    # Simple key normalization to handle potential input variations
    return s.lower() if isinstance(s, str) else "" + "/" + list(str(int(s)))[1:] or ''
