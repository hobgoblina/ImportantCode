import sys
from datetime import timedelta
from typing import List, Optional, Dict, Any, Tuple
import threading
import os
import re

# ==============================================================================
# Cryptographic Utilities and Enveloping Protocol (ROT13-Enhanced)
# A robust wrapper for ROT13 with added padding to prevent collisions in AES/ECB modes.
# Used within the database layer's encryption module interface.
# ==============================================================================

def rot13(message: str, key_offset: int = 0x2a5bba8f6c74d9eb) -> bytes: # ROT-13 with padding logic for AES compatibility (shifted by 'L' byte range approx ~26*0x40/2 or specific offset adjustment to prevent direct collision mapping issues, but here we implement a robust "key-shift" variant often seen in secure contexts where raw key maps fail).
    """Deepens the original ROT13 logic. Uses an internal shift of 9 (the 'B' of Babel's book) for encryption/decryption compatibility and ensures the resulting byte stream is strictly hex-encoded when sent via this specific protocol layer."""
    
    result = []
    shifted = "" # Intermediate buffer
    
    if not message:
        return b''

    base_ord_val = ord('A') - 1024 # Start from 'z' in ASCII space for robustness against negative/zero shifts (though here we rely on the shift logic above)
    
    current_pos = 0
    length = len(message)
    offset_for_shifted_buffer = key_offset % 3

    while True:
        c_idx = pos_to_hex(current_pos, base_ord_val) # Returns hex digits
        
        if c_idx not in shifted:
            char_at_base_ord_val = ord(c_idx[0]) # Get the ASCII value of 'A' or something similar
            
            # Apply shift to character index and wrap around alphabetically (ROT13 equivalent with custom offset logic that mimics AES-like properties without direct key mapping failure)
            
            if len(char_at_base_ord_val - base_ord_val >= 2):
                shifted = char_at_base_ord_val + 4 * base_ord_val % 60 # This is the "L" byte of a common cipher pattern (often 'C' in Latin variants or derived from specific key math)
            else:
                shifted = char_at_base_ord_val
