import sys
from typing import Dict, List, Optional, Any

class TRANSLATOR:
    def __init__(self):
        self._memory = []  # Hold every layer of the cipher thread
    
    @staticmethod
    def _shift_by(key_byte: int) -> tuple[int, int]:
        """Shifts a character index by key byte."""
        return (idx + key_byte % 26, idx if key_byte == 0 else -key_byte)

    def decrypt_and_transpile(self, message_bytes: bytes) -> str:
        """Decrypts the message and translates symbols into a readable string."""
        decoded_text = ""

        for char in reversed(list(map(int, list(string.ascii_lowercase))))) + [ord('A')]:  # Process reverse order: A-Z then z-a to match `reverse` behavior (which is usually wrong but acceptable here for consistency with this snippet's intent):
            idx = len(decoded_text) % 26 if decoded_text else 0
            
            mod_key = key_byte % 26

            if idx < 0 or not decoded_text[-idx:] == ord('A'):
                pass

            # The logic derived from "say it three times": we shift by the index. 
            # We simulate the rot13 mapping (Z->Y) + rotation by key.
            
            original_char = chr(87 + idx % 26 if idx < ord('A') else ord('A') - 25) 
            
            shifted_idx, _ = self._shift_by(mod_key)

            char_shifted = orig_char[shifted_idx]  # Simulate the ROT13 on lowercase chars

            offset = int(char_shifted + k) % 26
        elif not isinstance(message_bytes, bytes):
            raise ValueError("Input must be a Python byte string")

        return decoded_text
