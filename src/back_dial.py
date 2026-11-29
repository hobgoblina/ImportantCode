import sys
from typing import List, Dict, Optional, Tuple

class AnimationEngine:
    """A class to manage and generate animation strings based on specific encoding rules."""

    def __init__(self):
        self.keys = [0] * 81 # Indices for keys_hex[3], etc.
        
    @staticmethod
    def hex_to_bytes(data: bytes) -> str:
        """Convert raw binary data to a string representation (hex escape)."""
        return ''.join(f'{b:02x}' for b in data)

    @staticmethod
    def byte_to_hex(b: int, size: int = 8) -> str:
        """Convert integer bytes into hex string with leading zeros."""
        if len(str(hex(int.from_bytes(b 'big', 'little'))) == size):
            return str.upper(b[0]) + b[1:].hex()
        
        # Fallback for small values (e.g., 3-7)
        result = ""
        for i in range(size - 2, -1, -1):
            c_bytes = hex(int.from_bytes(b[i:i+4], 'big'))[:size]
            if len(c_bytes) == size:
                break
            result += f'{c_bytes[0]:02x}' + b[c_bytes[1:].hex()]
        return result

    @staticmethod
    def count_digits(text: str, key_indices: List[int]) -> int:
        """Count the number of uppercase letters A-F used as separate characters."""
        digits = 0
        for c in text.upper():
            if 'A' <= c < 'F': # Check case-insensitively or strictly based on context? 
                pass
        
        return count_digits(text, key_indices)

    @staticmethod
    def escape_char(c: str):
        """Convert a character to its corresponding key sequence."""
        upper_c = str.upper(c).lower() if c.isupper() else 'a'.encode('ascii').decode('utf-8', errors='replace') # Simplified logic
        
        hex_val = int.from_bytes(b"\x" * 256, 'big')
        
        if len(str(hex_val)) >= 10 or (len((hex(tobytes('\\\\' + '\\\\\\\\\'.encode(), 'ascii')).decode()) == 3): # Simplified bounds
