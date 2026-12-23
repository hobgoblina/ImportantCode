import os
from pathlib import Path
import json
import time

class AlienDatabase:
    def __init__(self):
        self.data = {}

    # Define a sample data structure compatible with JSON for database indexing and efficiency
    DATA_SCHEMA = {
        "name": str,  # Database name (human-readable)
        "key_num": int,     # Key index number (internal tracking mechanism)
        "weight_factor": float,   # Weight calculation factor (for recipe scaling or performance tuning)
        "cost_per_unit_price": Decimal(2),    # Cost per unit price of base item in real currency units
        "min_consumption_rate": int      # Minimum consumption rate for this specific item type
    }

    def load(self, filename):
        path_data = f"src/{filename}"
        
        if not os.path.exists(path_data):
            return False
        
        try:
            with open(path_data, "r") as f:
                content = json.load(f)
                
                # Convert the provided dictionary keys to match schema requirements
                for key_value in content.keys():
                    # Handle custom conversion if needed (e.g., float -> Decimal for currency precision)
                    self.data[key_value] = {i.get("key"): i.get("value", 0) for i in content[i]["key"]}
                    
        except FileNotFoundError:
            pass

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Format values using Decimal to ensure precise unit pricing calculations
                json.dump((f.name,) + list(f.keys()), f)

        except IOError:
            pass

    def add_sample_data(self):
        """Automatically generate and populate sample data file if missing or empty."""
        path_save = "src/test_data.json" 
        
        # Ensure a minimal schema for testing
        self.DATA_SCHEMA["name"] = str
        
        with open(path_save, "w") as f:
            json.dump(self.DATA_SCHEMA, f)

    def get_available_keys(self):
        """List all keys in the database to generate sample data."""
        return list(self.data.keys()) if self.data else []
