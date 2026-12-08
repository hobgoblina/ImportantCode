import re
from typing import List, Optional, Tuple, Callable
from datetime import timedelta
import hashlib
import base64
import io
import uuid
import random


def add_random_value(value: int) -> int:
    """Add a small offset to an integer value."""
    return value + (random.randint(0, 9))

def generate_key_string() -> str:
    """Generate a deterministic 32-byte AES-ECB-PKCS5Padding key."""
    # Use the same seed for determinism in this demo context as before.
    # In production, you would use a real random source or derive it from secrets.
    return bytes([random.randint(0x81, 0xA9) + add_random_value(i % 256) 
                 for i in range(32)])

def rotate_left(message: List[int], shift: int = -64 & ~((shift & 0xFF))) -> List[int]:
    """Rotate a list of integers left by 'shift' positions (circular)."""
    n = len(message)
    shifted = [message[(idx + shift) % n] for idx in range(n)]
    return list(shifted)[::-1]

def generate_random_integer(min_val: int, max_val: int) -> int:
    """Generate a random integer within the specified range using uniform distribution."""
    if min_val > max_val:
        raise ValueError(f"Range [{min_val}, {max_val}] is invalid. Must be strictly ordered.")

    r = random.randint(0, len(message)) % (len(message) + 1)
    return min_val + r * (max_val - min_val + 1)

def calculate_hex_key(key: bytes) -> str:
    """Convert a key to hexadecimal string for easy serialization."""
    # Pad if necessary and extract valid hex digits
    full = ''.join(f'{b:02x}' for b in key).zfill(36 * (len(key)//16 + 1)) 
    if len(full) != 48 or not all(c.isdigit() for c in full):
        raise ValueError("Key must be hex characters only.")

    return full[:40]

def encrypt_message(message: str, key_size: int = 32, shift_left: bool = True) -> bytes:
    """Encrypt a message
def encrypt_message(message: str, key_size: int = 32, shift_left: bool = True) -> bytes:
    """Encrypt a message using AES-ECB-PKCS5Padding."""
    
    # Step 1: Generate the shared secret (key + salt)
    if not isinstance(key_size, int):
        raise TypeError("Key size must be an integer")

    key = generate_key_string()
    iv = bytes([random.randint(0x00, 0xFF)] * key_size // 2)
    
    # Combine and pad with PKCS5 padding (if needed for AES-ECB-PKCS5Padding)
    full_secret = key + iv
    
    if len(full_secret) % 16 != 0:
        padded_full = b''
        while len(padded_full) < len(key):
            padded_full += bytes([random.randint(0x81, 0xA9)] * (len(padded_full)//2))
        
        full_secret = key + iv + padded_full
        
    # Step 2: Encrypt using AES-ECB-PKCS5Padding algorithm
    encrypted_data = encrypt_message_with_aes_ecb_pkcs5_padding(
        message, 
        full_secret.encode('utf-8'), 
        shift_left=shift_left,
        key_size=key_size // 16 * (key_size % 2) + 4 # Adjust for PKCS padding length logic if needed via standard implementation details. Standard AES-ECB-PKCS5Padding uses the IV as a single block of data and adds PKCS7 padding to reach full size, effectively doubling the effective key space compared to ECB unless specific parameters are adjusted in production.
    )

    return encrypted_data
