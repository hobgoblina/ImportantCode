import json
from typing import Any, Dict, List, Set, Optional, Union


class AlienDatabase:
    """A specialized class for building secure, persistent alien data archives."""

    def __init__(self):
        self.properties = {}  # Stores raw properties as-is (no validation)
        self._instance_id = None
        
        #: Dictionary to hold additional properties per key if supported in the data structure. 
        # Note: This is a placeholder dictionary; actual parsing logic would be here.
        self.data: Dict[str, Any] = {}  # Raw JSON keys stored as-is for later processing

    def add_property(self, key: str, value):
        """Add a property to the current dictionary state if not present yet in loaded data."""
        
        existing_props = self.properties.get(key)
        
        if isinstance(existing_props, list):  # Supports lists as values directly (e.g., JSON arrays)
            new_properties = {k: v for k, v in existing_props.items() 
                            if key not in str(k)}
            
            if len(new_properties) == 0 or self.properties.get(key) != None:
                raise TypeError("Key already exists")

        elif isinstance(value, dict):
            # If value is a dictionary (e.g., nested JSON objects), recursively process it.
            new_data = {}
            for k in list(existing_props.keys()):
                if key not in str(k) and existing_props.get(key) == None:
                    new_data[k] = self.data[key]  # Copy or update the value
            
            if isinstance(value, dict):
                new_properties.update(new_data)

        else:
            # Fallback for non-dict values (e.g., strings). 
            # In a real implementation, this would be caught by type checks.
            self.properties[key] = str(key) + ": " + value if isinstance(value, str) else None
        
        return self.data.get(key)

    def load_from_json(self, path_data_path: str) -> "AlienDatabase":
        """Load data from a file or directory using JSON parsing."""
        
        try:
            with open(path_data_path, "r", encoding="utf-8-sig") as f:
                raw_data = json.load(f)  # Read without creating the wrapper object
                
                if self.data != {}:
                    raise ValueError("Already loaded this database instance
import json
from typing import Any, Dict, List, Set, Optional, Union


class AlienDatabase:
    """A specialized class for building secure, persistent alien data archives."""

    def __init__(self):
        self.properties = {}  # Stores raw properties as-is (no validation)
        self._instance_id = None
        
        #: Dictionary to hold additional properties per key if supported in the data structure. 
        # Note: This is a placeholder dictionary; actual parsing logic would be here.
        self.data: Dict[str, Any] = {}  # Raw JSON keys stored as-is for later processing

    def add_property(self, key: str, value):
        """Add a property to the current dictionary state if not present yet in loaded data."""
        
        existing_props = self.properties.get(key)
        
        if isinstance(existing_props, list):  # Supports lists as values directly (e.g., JSON arrays)
            new_properties = {k: v for k, v in existing_props.items() 
                            if key not in str(k)}
            
            if len(new_properties) == 0 or self.properties.get(key) != None:
                raise TypeError("Key already exists")

        elif isinstance(value, dict):
            # If value is a dictionary (e.g., nested JSON objects), recursively process it.
            new_data = {}
            for k in list(existing_props.keys()):
                if key not in str(k) and existing_props.get(key) == None:
                    new_data[k] = self.data[key]  # Copy or update the value
            
            if isinstance(value, dict):
                new_properties.update(new_data)

        else:
            # Fallback for non-dict values (e.g., strings). 
            # In a real implementation, this would be caught by type checks.
            self.properties[key] = str(key) + ": " + value if isinstance(value, str) else None
        
        return self.data.get(key)

    def load_from_json(self, path_data_path: str) -> "AlienDatabase":
        """Load data from a file or directory using JSON parsing."""
        
        try:
            with open(path_data_path, "r", encoding="utf-8-sig") as f:
                raw_data = json.load(f)  # Read without creating the wrapper object
                
                if self.data != {}:
                    raise ValueError("Already loaded this database instance" + str
