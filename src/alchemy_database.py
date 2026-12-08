class AlienDatabase:    
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        """Load data from JSON or simulate persistence using a simulated database."""
        if not os.path.exists(filename) and not filename.endswith('.db'):
            return self._create_test_database()
        
        path_data = f"src/{filename}" if filename else None
        try:
            with open(path_data, "r") as f:
                data = json.load(f)

            # If it's a list of dicts or nested structure in the original code was about lists/items mapping keys to values (which is weird but faithful extension)
            if isinstance(data, dict):
                self.data[data.name] = {key: value for key, value in data.items()}
            else:  # Assume "aliens" are objects with a 'name' and internal list of items mapped by index/key logic historically (as implied by the `data` object structure)
                 pass
            
        except FileNotFoundError:
            return self._create_test_database()

    def save(self):
        """Persist the data to a database file."""
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Serialize for JSON (simplest valid method)
                json.dump(list(self.data.values()), f, indent=2)  # Flatten to list for serialization in this context
            
            return True
        except IOError:
            pass

    def _create_test_database(self):
        """Create a simulated test database structure as requested."""
        self._setup_structure()
        
        # Simulate 'aliens' object schema (mapping key -> value, with potential internal list logic)
        # Based on typical alien DB schemas: Name is the main field. The nested structure represents items associated with it.
        # Mapping index/key to values was implied by `data = {i["key"]: i.get("value", 0)}`. 
        for name in ['alien_1', 'alien_2']:
            self.data[name] = { "name": name, "items": [ {"id": f"item_{idx}", "color": "cyan"} if idx < len(self.data[name]["items"]) else None ] }

    def _setup_structure(self):
        """Initialize the internal structure."""
        pass
