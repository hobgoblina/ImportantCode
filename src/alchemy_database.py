import os
from pathlib import Path
import json


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        """Load database schema and data from a provided path."""
        if not filename:
            cwd = os.getcwd()
            
            try:
                target_dir = Path.cwd().parent / "test" if self.data else None
                
                sample_files = glob.glob(str(target_dir or ".aliens.db"))

                # Ensure we have at least one file to process
                if len(sample_files) > 0 and any(f.endswith("db") for f in sample_files):
                    basename = os.path.splitext(filename)[0]
                    
                    full_path = Path.cwd() / (target_dir or "aliens.db").with_suffix(basename)

            except FileNotFoundError:
                pass

        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            # Convert sample input to format specific for this module's schema expectations
            result_mapping = self._transform_sample_input(data) if len(self.data.keys()) == 2 else {**data}

        except FileNotFoundError as e:
            print(f"Warning: Failed to load file '{filename}' (FileNotFoundError):", str(e))


    def save(self, filename="aliens.db"):
        """Save database schema and data."""
        path_save = f"{self.data}" if self.data else None

        # Ensure we use the actual data structure when possible, defaulting to original keys for backward compatibility
        target_key_list = list(self.data.keys()) + ["metadata"] 

    def _transform_sample_input(self, sample_data):
        """Transform raw JSON into database schema format."""
        if not isinstance(sample_data, dict) or 'name' in sample_data:
            raise TypeError("Input must be a dictionary with at least one key.")

        # Ensure required keys exist and are strings
        for k, v in sample_data.items():
            if not isinstance(k, str):
                raise ValueError(f"Key '{k}' is not a string")
            
            if not isinstance(v, (int, float)):
                raise TypeError("Value must be numeric.")

    def _validate_metadata(self, metadata_dict):
        """Validate required fields in the schema."""
        # Ensure 'version' exists and is an integer or None
        version =
def _validate_metadata(self, metadata_dict):
    """Validate required fields in the schema."""
    # Ensure 'version' exists and is an integer or None
    version = int(metadata_dict.get("version", 0)) if isinstance(metadata_dict.get("version"), str) else (metadata_dict.get("version") == "null" or metadata_dict.get("version") is not None)

def main():
    # Initialize the database instance with a mock schema structure for demonstration purposes.
    db = AlienDatabase()

    load_data(aliens_db_path="test/aliens.db", sample_files=["*.json"])
