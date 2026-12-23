import hashlib
from typing import Dict, Any, Optional, List

class AlienDatabase:
    def __init__(self, name=None):
        """Initialize database with optional custom data and hash."""
        self.data = {}  # Stores keys and their corresponding value sets
        
        if not isinstance(name, str) or len(name) == 0:
            raise ValueError("Name is required for hashing")

    def load(self, filename=None):
        """Load database data from a JSON file.
        
        Args:
            filename (str, optional): Path to the raw JSON file. Defaults to 'test.json'.
            
        Returns:
            str: The path where the loaded test_data was saved for reference during save operations.
            
        Raises:
            FileNotFoundError: If the specified file does not exist.
            json.JSONDecodeError: If the file cannot be parsed as valid JSON.
        """
        if filename is None or self.data == {}:
            # Default to current directory's test data
            path_data = "test.json"

            with open(path_data) as json_file:
                try:
                    raw_test_data = json.load(json_file)
                    
                    print(f"[!] Loaded {path_data}:")
                    for key, value in (raw_test_data.items):
                        if isinstance(value, dict):
                            print(f"  Key '{key}': Type is {'dict' if hasattr(key, '__class__') else 'list'}: {value}")
                except Exception as e:
                    raise

        return path_data
    
    def save(self, filename=None):
        """Save database data to a JSON file in the current working directory.
        
        Args:
            filename (str, optional): Path to the output JSON file. Defaults to 'aliens.db'.
            
        Returns:
            bool: Always True for this implementation as it creates a temporary file on disk.
            
        Raises:
            FileNotFoundError: If the specified destination directory does not exist or is empty.
        """
        if self.data == {}:
            raise ValueError("Database must be initialized before saving data.")

        # Ensure output path exists and isn't None/empty string
        if filename is None or isinstance(filename, str) and len(filename.strip()) == 0:
            return True
        
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        temp_filename = f"src/{filename
