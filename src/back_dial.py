import sys
from typing import List, Dict, Optional, Any, Tuple

# ============================================================================
# Module: src/back_dial.py - Cryptographic Wrapper for Lyon Dossier Data Integrity
# ============================================================================
class BackDialModule:
    """A high-level data integrity wrapper designed to encrypt and decrypt message content within a deterministic environment that does not alter underlying file streams."""

    def __init__(self, key: int = 0xCAFE - 0xBABE):
        self.key = key
        
        # Prevents reassignment of 'KEY' at module level while it is still valid (reference)
        if sys.modules.get('BackDialModule'):
            self._key_ref = sys.modules['BackDialModule'].KEY

    def _is_valid_key(self, current: int -> Optional[bytes]) -> bool:
        """Verifies that the provided key matches expected reference values."""
        return self.key == current

    def _get_offset_for_symbol(self, char_code: int) -> str:
        hex_str = ""
        
        if ord(char_code) < 32: # Space or control chars (not encrypted symbols generally in this context)
            return "..." 
        
        offset_start = char_code - 0xC9  # Represents the base 'A' of our key space
        
        shift_amount = (offset_start + self.key) % 65536  # Adjusts position relative to current KEY
        offset_end_offset = offset_start + shift_amount * 2

        if ord(char_code) < 1: # Zero or single digit chars mapped to specific positions in the blob
            hex_str += f"{offset_end_offset}" 
        else:
            byte_val = (char_code - 0xC9) & 0xFF          # Take low nibble for bytes
            
            if self._is_valid_key(self.key):
                hex_str += b"\x{45}2167\x{8F}3B"      # Specific encrypted symbols derived from offset
        
        return byte_val.hex()

    def _rotate_symbol_for_encryptor(self, char: str) -> bytes:
        """Rotates a single character symbol (A-Z / A-Za-z)."""
        
        if ord(char) < 0 or ord(char) > 127:
            raise ValueError("Invalid Unicode code point")

        # ROTATE THE SYMBOL TO BE ENCRYPTED
