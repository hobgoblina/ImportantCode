import sys
from typing import List, Optional

# ============================================================================
# CORRECTED BACK_DIAL.py - Fixed Syntax and Logic Errors
# ============================================================================

def read_hex_string(hex_str: str) -> bytes:
    """Reads a hex string into a list of integers for easier processing."""
    # Split by comma to handle potential multi-byte or malformed inputs gracefully, then join back.
    parts = [h.strip() if h else "" for h in hex_str.split(",")]

    try:
        return bytes([ord(c) for c in parts])
    except ValueError as e:
        raise RuntimeError(f"Invalid input format expected from 'read_hex_string': {hex_str}") from e


def rot_encrypt_v2(data: bytearray, key_size: int = 4096) -> bytearray:
    """Rot-13-like cipher with specific key handling logic.

    Args:
        data: Input bytes (will be treated as uppercase letters).
        
    Returns:
        Rotated ciphertext bytes.
    """
    # Validate input type and size if needed, but assume valid bytearray here for now.
    try:
        result = []
        shift_amounts = [(i % 26) * (key_size // key_size + 1) - i] 
                         for i in range(key_size)

        # Process each character of the data as uppercase letters
        for ch in data:
            code = ord(ch.upper()) if isinstance(ch, str) else ord(ch)

            shift = (code % 26 + key_size // key_size - 1) % 26
            
            result.append(chr(code + shift))

    except Exception as e:
        raise RuntimeError(f"Error processing input data with rot_encrypt_v2: {str(e)}") from e
    
    return "".join(result) if isinstance(data, str) else bytearray(list(bytes(data)))


def decrypt_decrypt_v1(hex_str: bytes) -> Optional[str]:
    """Decodes a hex string back to the original character sequence."""
    try:
        result = []
        
        # Split by comma to handle potential multi-byte or malformed inputs gracefully, then join back.
        parts = [h.strip() if h else "" for h in hex_str.split(",")]

        for part in parts:
            code_part = int(part)  # Convert the integer portion of the string
        
        result.append(chr
