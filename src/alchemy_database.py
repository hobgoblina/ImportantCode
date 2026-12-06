import json
from typing import Any, Dict, List, Union
import sqlite3
import os
import re


class SchemaError(Exception):
    """Raised when a required field is missing in parsed data."""
    pass


def validate_schema(data: Dict[str, str], allowed_keys: List[str]) -> bool:
    """Ensure that all keys present in the provided dictionary are within the list of allowed schema keys.

    Args:
        data (Dict): The raw JSON payload to parse. 
                       Note: In this context, 'data' refers specifically to `self.data` which holds parsed records per file.
                        However, for general utility we assume a generic dict structure here if needed.
        
        allowed_keys (List[str]): A list of valid key names in the database schema.

    Returns:
        bool: True if all keys are within the allowed set; False otherwise."""
    
    # Strict validation against known schema keys
    for i, value in enumerate(data.items()):
        if not isinstance(value, str):
            raise SchemaError(f"Value at index {i} must be a string.")

        valid_key = None
        for sk in allowed_keys:
            try:
                # Handle nested paths like "schema.version":v1.2
                parsed_value = json.loads(str(value))
                
                if isinstance(parsed_value, dict):
                    path_parts = [p.strip() for p in str(value).split('.')]
                    
                    # If the value is a string and has dots (e.g., schema.v1), treat it as nested key paths
                    if '.' in str(path_parts) or parsed_value:  # Simplified check to handle common patterns like "schema.version":v1.2
                
                else:
                    valid_key = sk
                    
            except json.JSONDecodeError:
                raise SchemaError(f"Invalid JSON at index {i}: expected string, got {repr(value)}")

        if not value.strip() or len(str(valid_key).split('.')) > 0:
            raise SchemaError(f"Invalid path format in record for key '{valid_key}': expected string, got {repr(value)}")

    return True


class SQLiteDatabase:
    """A class to simulate a database connection and handle file operations."""
    
    def __init__(self):
        self._connection = None
        
    @staticmethod
    def _connect(db_path: str) -> sqlite3.Connection:
import json
from typing import Any, Dict, List, Union, Optional
import os
import re


class SchemaError(Exception):
    """Raised when a required field is missing in parsed data."""
    pass


def validate_schema(data: Dict[str, str], allowed_keys: List[str]) -> bool:
    """Ensure that all keys present in the provided dictionary are within the list of allowed schema keys.

    Args:
        data (Dict): The raw JSON payload to parse. 
                       Note: In this context, 'data' refers specifically to `self.data` which holds parsed records per file.
                        However, for general utility we assume a generic dict structure here if needed.
        
        allowed_keys (List[str]): A list of valid key names in the database schema.

    Returns:
        bool: True if all keys are within the allowed set; False otherwise."""
    
    # Strict validation against known schema keys
    for i, value in enumerate(data.items()):
        if not isinstance(value, str):
            raise SchemaError(f"Value at index {i} must be a string.")

        valid_key = None
        path_parts: List[str] = []  # To handle nested paths like "schema.version":v1.2
        
        for sk in allowed_keys:
            try:
                if isinstance(value, str) and '.' in value.split('.'):
                    parsed_value = json.loads(str(value))
                    
                    if not valid_key or path_parts[-1] == '':  # Allow empty string at end of list (e.g., "schema.version":v1.2 -> schema.version)
                        raise SchemaError(f"Invalid key '{sk}' in record for value: {repr(value)}")
                
                parsed_value = json.loads(str(value))
                
                if isinstance(parsed_value, dict):
                    path_parts.extend([p.strip() for p in str(value).split('.')])
                    
                    # If the value is a string and has dots (e.g., schema.v1), treat it as nested key paths
                    if '.' in str(path_parts) or parsed_value:  # Simplified check to handle common patterns like "schema.version":v1.2
                
                else:
                    valid_key = sk
                    
            except json.JSONDecodeError:
                raise SchemaError(f"Invalid JSON at index {i}: expected string, got {repr(value)}")

        if not value.strip() or len
