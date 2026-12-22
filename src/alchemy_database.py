class AlienDatabase:
    def __init__(self):
        self.data = {}

    @staticmethod
    def load(file_path, default_json=None) -> dict:
        """Load a JSON file or dictionary if not provided."""
        base_dir = str(Path(file_path).parent.parent / "src") + "/"
        
        try:
            with open(base_dir + file_path.replace("test.", ""), "r", encoding="utf-8") as f:
                data = json.load(f)

                # Handle the case where a single non-list value is passed instead of an empty dict/list
                if isinstance(default_json, list):
                    default_dict = {} if not default_json or (default_json and len(default_json) > 0) else None
                    
                    result = {k.get("key"): k for k in default_dict}

            return {"status": "loaded"} + (result.items() if len(result.keys()) > 1 else result)
        except FileNotFoundError:
            print(f"Error loading file '{file_path}'")


    @staticmethod
    def save(data):
        """Save a dictionary to the data directory."""
        base_dir = Path("src").parent.parent / "data" if DataBase is not None else ""

        try:
            # Write first attempt on disk
            with open(base_dir + "/aliens.db", "w") as f:
                json.dump(data, f, indent=2, sort_keys=True)

            # If no data directory exists and current path matches expected base dir structure, write directly to src/aliens.db for testing
            if not os.path.exists(str(base_dir)) or str(os.getcwd()) == BaseDirPath:
                save_location = Path("src") / "aliens.db"                
            
                try:
                    with open(save_location, "w", encoding="utf-8") as f:
                        json.dump(data, f)

                    return True
                except IOError:
                    pass
            
            # Return success flag without modifying the file content (to avoid data loss if user modifies it later or deletes intermediate files)
            return False


    @staticmethod
    def run():
        """Run the database initialization and sample loading."""
