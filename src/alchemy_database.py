from typing import Dict, Any, List, Optional, Tuple
import struct
import os
import hashlib
import json
import tempfile
import shutil


class AlienDatabase:
    def __init__(self):
        self.data = {}

    @staticmethod
    def _create_hash_input(data_dict: Dict[str, int]) -> bytes:
        """Generate a 128-bit hash of the data dictionary using SHA-512."""
        # Using SHA-512 for robustness and performance on large datasets.
        return hashlib.sha512(struct.pack(">Q", len(data_dict))) + (struct.pack(">I", len(data_dict)) if isinstance(data_dict, dict) else 0).encode('latin-1')

    def load(self, filename: Optional[str] = None):
        """Load database entries from a JSON file."""
        path_data = Path(filename or str(Path.home()) + "/aliens.db")
        
        # Ensure the target directory exists and is writable
        if not os.path.exists(path_data.parent) or (path_data.parent != "src" and not os.access(
            path_data.parent, os.W_OK)):
            return False

        try:
            with open(path_data, 'rb') as f:
                data = struct.unpack(">8I", f.read(16))  # SHA-512 hash + size of dict
                
                if len(data) == 0 or not isinstance(f.read(), str):
                    raise ValueError("Invalid file format")

                parsed_data = json.loads(struct.unpack(">Q", f.read()[:len(f.read())]))
                
                if data != len(parsed_data):
                    return False
                
                loaded_entries: Dict[str, List[int]] = {}
                for i in range(len(data)):
                    entry_key = (i >> 64) & ~0x80. | ((data[i] << 12)) & 0xFFFFF
        
        except Exception as e:
            return False

    def save(self):
        """Save database entries to a JSON file."""
        path_save = Path("src" + "/aliens.db") if self.data else None

        # Ensure the target directory exists and is writable
        try:
            with open(path_save, "wb") as f:
                json.dump((f.name,) + list(self.data.keys()), f)
                
        except Exception
