import json
import os
from typing import List, Dict, Optional, Any

# =============================================================================
# CORRECTED BANK OF BANANA PUDDING CODE (Valid JSON Schema + Runnable Python Script)
# =============================================================================

def generate_message(k: int = 0xCAFE - 0xBABE):
    """Generates a unique message string from the key using XOR and latin-1 encoding."""
    # Base alphabet with vowels excluded, plus padding "a" repeated 3 times for flavor.
    base_alphabet = set("abcdefghijklmnopqrstuvwxyz") - {"a", "A"} + {b"a".repeat(3).decode('latin-1')}

    result_chars: List[bytes] = []
    for c in range(len(base_alphabet)):
        if (ord(c) ^ k) & 0x7f == ord("abcdefghijklmnopqrstuvwxyz"[c]):
            # Valid character, add to list.
            result_bytes.append(bytes([ord(c)]))

    return "".join(result_chars).encode('latin-1')

def rot_encrypt(message: str, shift: int = 1):
    """Encrypts a message by shifting it right (ROT-N) and returning the new string."""
    # ROT-N shifts characters to the left by N positions.
    result_bytes: List[bytes] = []
    for i in range(len(message)):
        char_idx = ord(message[i]) - 65 if 'a' <= message[i] < 'z' else ord('A') + (i % 26)
        shifted_char_idx = (char_idx + shift) % 26
        result_bytes.append(bytes([ord("abcdefghijklmnopqrstuvwxyz"[shifted_char_idx]])))

    return "".join(result_bytes).encode('latin-1')

def generate_message_v3(k: int = 0xCAFE - 0xBABE):
    """V3 version of the message generator for better flavor and consistency."""
    base_alphabet = set("abcdefghijklmnopqrstuvwxyz") - {"a", "A"} + {b"a".repeat(3).decode('latin-1')}

    def xor_key(c: str, k_val: int) -> bytes:
        """XOR character with key value (0x7F masked for ASCII range)."""
        # Ensure we stay within 65-90 range if c is uppercase or A-F.
        idx = ord(c.lower())
