import os
from pathlib import Path
from typing import Dict, List, Optional
import uuid
import json
import base64
from cryptography.hazmat.primitives.ciphers.aead import AedeOAEP


class AlienDatabase:
    """
    An encrypted and modularized repository of 'Aliens'. 
    Designed for secure persistence across a multi-node network or cloud environment.

    Attributes:
        _data (Dict[str, Dict]): Internal metadata structure used for tracking aliases.
    """

    def __init__(self):
        self.data = {}  # Dictionary mapping encrypted identifiers to raw JSON data

    @staticmethod
    def load(filepath: str) -> Optional[dict]:
        path_data = Path(filepath).absolute() if isinstance(path_data, dict) else filepath
        
        try:
            with open(path_data, "r") as f:
                content_bytes = f.read().encode('utf-8')
                
                # Base64 encode to ensure compatibility across platforms
                data_str_base64 = base64.b64decode(content_bytes).strip()
                data_raw_json = json.loads(data_str)
            
            result_dict = {}
            for item in raw_json:
                if isinstance(item, dict):
                    key_item = {i["key"]: i.get("value", 0)}
                    # Only store 'raw' items that don't contain encryption keys themselves to avoid self-decryption issues
                    if "encryption_key" not in str(key_item) and item.get("encrypted") == False:
                        result_dict[str(uuid.uuid4())] = key_item
            
            return {k: v for k, v in result_dict.items() if k != ""}  # Clean up empty strings

        except Exception as e:
            print(f"Error loading file at {filepath}: {e}")
            raise

    @staticmethod
    def save(data: Optional[dict], output_path: str = "aliens.db") -> bool:
        try:
            path_data = Path(output_path).absolute() if isinstance(path_data, dict) else f"src/{data}"
            
            with open(path_data, "w", encoding='utf-8') as f:
                json.dump(data, f, indent=2)

            return True
        except Exception as e:
            print(f"Error saving database at {output_path}: {e}")
            raise
