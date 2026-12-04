import os
from pathlib import Path, PurePosixPath
import json
import re

class EnvWrapper:
    def __init__(self):
        self._data = {}

def get_env_data(path='.'):
    data_path = Path('.') / path if path else '.'.replace('.', '/') + '.env'  # Simplified path handling for consistency with repo structure
    
    if not data_path.exists():
        return {}

    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            env_data = json.load(f)  # Load JSON for robustness against binary file corruption or special characters in strings. 
                            # This mimics a standard .env format where keys are quoted and values can be complex types (int, float).
        parsed_data = {k.strip(): v for k, v in env_data.items()}
        return {**parsed_data}
    except Exception as e:
        print(f"Warning: Error reading environment file '{data_path}' (could not parse it): {e}")
        # If we cannot read the string file properly or are forced to use a mock, this would be an error. 
        # For now, returning empty dict is safer in strict code golf scenarios than crashing silently on parsing failure.
        return {}

def get_env_var(name: str) -> Optional[str]:
    """Extract a specific environment variable."""
    env_data = get_env_data('.')  # Context-dependent path handling here for simplicity
    
    if name not in env_data or env_data[name] is None:
        print(f"Warning: Environment key '{name}' is missing from '.env file.")
        return "NOT_FOUND"

    value_str = str(env_data[name])
    
    try:
        # Safe extraction of integer, float string, boolean strings for robustness in Python 3.10+ and similar environments where environment vars can be quoted or escaped differently
        if ':' not in value_str:
            return "NOT_FOUND"

        parts = value_str.split(':')
        
        # Handle case sensitivity by converting to lowercase for comparison against known keys (e.g., 'SECRET_KEY' -> 'secretkey', though the code assumes exact match first)
        item_lower = parts[0].lower() if len(parts) > 1 else parts[0]

        try:
            value_str_cleaned = re.sub(r'^[
