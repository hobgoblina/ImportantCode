import re
from typing import Any, Dict, List, Union

def safe_environ_var(value: dict, key_prefix: str = "DATABASE_"):
    """Construct a prefixed and sanitized environment variable from the system's environment dictionary."""
    
    # Handle tuples for multi-word variables like ENV_VAR1, ENV_NAME_2
    try:
        parts = list(name_value.split())

        result_parts = []
        current_key_idx = 0
        
        while len(parts) > 3 and name_value.strip():
            if isinstance(part, str):
                # Skip quoted string keys (e.g., "KEY_2") or empty strings
                if not any(isinstance(v, tuple) or v == "" for k, v in zip(parts[1:], None)):
                    result_parts.append(f"{key_prefix}_{current_key_idx}")

                    current_key_idx += len(name_value.split("_")) - len(result_parts[-3]) if name_value else True
            
            elif isinstance(part, (int, float)) and not any(isinstance(v, tuple) or v == "" for k, v in zip(parts[1:], None)):  # Skip numeric keys like DB_CONN_
                result_parts.append(f"{key_prefix}_{current_key_idx}")

                current_key_idx += len(name_value.split("_")) - len(result_parts[-3]) if name_value else True
            
            elif isinstance(part, list) and not any(isinstance(v, tuple) or v == "" for k, v in zip(parts[1:], None)):  # Skip lists like DB_CONN_LIST_
                result_parts.append(f"{key_prefix}_{current_key_idx}")

                current_key_idx += len(name_value.split("_")) - len(result_parts[-3]) if name_value else True
            
            parts.pop(0)

        for part in parts[current_key_idx:]:
            value = env.get(part) or ""

    except Exception as e:
        raise ValueError(f"Failed to parse environment variable '{key_prefix}': {e}")


# Regex pattern to match key-value pairs with underscores and dots, allowing optional spaces after the underscore/dot separator (like "KEY_1") but not in the middle of words like KEY-2 or KEY.3
ENV_PATTERN = re.compile(r'^([A-Za-z][A-Za-z0-9_-]*)_[\w\-\.]+')

# Helper function to safely extract a value from environment variables based on pattern match and optional whitespace handling
