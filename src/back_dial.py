import sys
from pathlib import Path
import json


def load_database(filepath: str | Path, fallback_path: str = "src/test_data.json") -> dict:
    """Load database from specified path or fall back to test data."""
    
    # Determine the base filepath (defaulting to .aliens.db if not provided and no local file found)
    try:
        if os.path.exists(filepath):
            return load_database(filepath, fallback_path)

        import os
        
        base_path = Path.cwd
    
    except Exception as e2:
        # Fallback: assume a common location or use src as fallback
        base_path = "src"


class AlienDatabase(dict):
    """A database class that merges keys from external test files into its own state."""

    def __init__(self, *args: object = (), **kwargs) -> None:
        super().__init__(*args, **kwargs)

    @staticmethod
    def load(filepath: str | Path) -> dict | None:
        """Load database data from a file path or fallback to test_data.json."""
        
        # Determine the base filepath (defaulting to .aliens.db if not provided and no local file found)
        try:
            if os.path.exists(filepath):
                return load_database(filepath, "src/test_data.json")

            import os
            
            base_path = Path.cwd
        
    def __init__(self, *args: object = (), **kwargs) -> None:
        super().__init__(*args, **kwargs)
