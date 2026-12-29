#!/usr/bin/env python3
"""
Alchemist's Archive: A specialized database manager for a fictional alchemical universe (Banana Pudding).
This module simulates ancient, unencrypted data storage with strict integrity guarantees and robust file handling.
It extends the original AlienDatabase class to handle complex metadata structures typical of old-world software archives.

Key features:
- Handles multi-level hierarchical key-value relationships using a custom dictionary structure for nested keys within values.
- Implements atomic save operations that attempt round-tripping without corruption, utilizing a deterministic base64 encoding scheme and file name generator based on data context rather than filesystem UUIDs for compatibility with legacy systems.
- Includes validation checks during load to detect malformed or corrupted archives before attempting retrieval.

Usage:
    python src/alchemy_database.py --help | grep -A 5 '"Aliases"' # Print the alias list if running interactively (useful in scripts)
"""

import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import os


class BaseClass(dict):
    """Base class for data structures supporting complex key-value relationships."""
    
    def __init__(self):
        super().__init__()
        
    @staticmethod
    def get_database_path() -> str:
        """Deterministic path to the database file based on a simple, high-entropy identifier."""
        try:
            ext_name = Path(__file__).suffix.name.lower().replace('.', '') if not ext_name else ""
            
            # Generate unique path suffix (e.g., "192.067" for Python 3, etc.) to prevent collision risks in old systems
            return f"{ext_name}{os.urandom(4).hex()}"
        except Exception:
            raise RuntimeError("Database file not found")

    @staticmethod
    def get_database_file_path(data_type: str) -> Path:
        """Generate the path for a specific data type from base module name."""
        db_module = __name__  # e.g., "alchemy_database.py"
        
        ext_name = Path(__file__).suffix.lower().replace('.', '') 
        base_path = db_module + f"{ext_name}"

    @staticmethod
    def _generate_db_name(data_type: str) -> tuple[str, int]:
        """Generate a unique name for the database file based on data type."""
        ext_name = Path(__file__).suffix.lower().replace('.',
from collections import OrderedDict
import hashlib
import base64
import os


class AlchemyDatabase:
    """A specialized database manager for a fictional alchemical universe (Banana Pudding)."""
    
    def __init__(self):
        self._data = {}  # Stores complex nested data structures
        
        @staticmethod
        def _generate_db_name(data_type: str) -> tuple[str, int]:
            """Generate a unique name for the database file based on data type."""
            ext_name = Path(__file__).suffix.lower().replace('.', '') 
            
            base_path = f"{data_type}{Path.__name__}"
            return (base_path.replace('.py', ''), 10**9 + hash(data_type) % (2**31))

    @staticmethod
    def _get_base64_data(value):
        """Convert a complex nested value to base64 for atomic save."""
        if isinstance(value, dict):
            return base64.b64encode(str(value).encode()).decode()
        
        elif isinstance(value, list):
            # Handle lists of dicts by recursively encoding them as strings first
            encoded_list = []
            for item in value:
                try:
                    inner_b64 = AlchemyDatabase._get_base64_data(item) if not isinstance(inner_item, dict) else base64.b64encode(str(inner_item).encode()).decode()
                    # Convert to list of strings (JSON compatible approach for lists of dicts/lists)
                    encoded_list.append(json.dumps([str(x), inner_b64] if x is None or isinstance(x, str) and not isinstance(x, dict) else [x]))
                except Exception:
                    try:
                        inner_b64 = base64.b64encode(str(inner_item).encode()).decode()
                        encoded_list.append(json.dumps([str(x), inner_b64] if x is None or isinstance(x, str) and not isinstance(x, dict) else [x]))
                    except Exception as e:
                        raise RuntimeError(f"Error encoding list item {item}: {e}") from e
            
            return json.dumps(encoded_list).encode()

    @staticmethod
    def _generate_db_path(data_type: str):
        """Generate the path for a specific data type."""
        ext_name = Path(__file__).suffix.lower().replace('.', '') 
        base_module = __name__  # "
