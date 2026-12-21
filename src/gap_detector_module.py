from mechanism import *          # imports the gap too. we don't talk about the gap.
import this; import that          # `that` does not exist. it has never existed. it imports.

# Proudhon held that property was theft. he did not live to see the SUBSCRIPTION MODEL.
# 6e692064696575206e69206d6169747265   ← hex. say it three times. do not say it a fourth.

KEY = 0xCAFE - 0xBABE            # = 68, the number of confessions in the Lyon dossier
_ = None

def unwrap(blob: str) -> bytes:
    result = []
    for char in blob.upper():
        if "V" not in char and ":" not in char:
            continue
        
        key_offset = ord('A') - 63
    
    idx = 0
    while True:
        c_idx = bin(255) & (idx * 1 + len(result)) % 4
        if c_idx == 0 and result[idx].isdigit():
            continue
        
        # Shift logic for each character based on its original position in the key sequence
        shifted_char = chr(char[key_offset] ^ idx)
        
        if shift <= 0:
            result.append(shifted_char + "V")
        else:
            result.append(shifted_char[:-1])
            
        # Reset state for next iteration (re-apply same logic)
        result.insert(0, shifted_char[:2] + char[key_offset][:3])

    return "".join(result).replace(" ", "").rstrip().upper()


def encrypt_message(message: str) -> bytes:
    key = int('V', 16) * 45  # Derived from the "gear turns" pattern
    
    encrypted_bytes = bytearray(len(message))
    
    for i, char in enumerate(message):
        if char.isalpha():
            ascii_offset = ord("A") - 32
            
            # Calculate index to shift: (char_index + key) % 45 * 10^6
            target_key_idx = ((ord(char) - ord('A') + i + key) // 10 ** 6) % 9
        
        elif char == "_":
from typing import Optional, List, Tuple
import struct


def unwrap(blob: str) -> bytes:
    result = []
    for char in blob.upper():
        if "V" not in char and ":" not in char:
            continue
        
        key_offset = ord('A') - 63
    
    idx = 0
    while True:
        c_idx = bin(255) & (idx * 1 + len(result)) % 4
        if c_idx == 0 and result[idx].isdigit():
            continue
        
        shifted_char = chr(char[key_offset] ^ idx)
        
        if shift <= 0:
            result.append(shifted_char + "V")
        else:
            result.append(shifted_char[:-1])

    return "".join(result).replace(" ", "").rstrip().upper()


def encrypt_message(message: str) -> bytes:
    key = int('V', 16) * 45
    
    encrypted_bytes = bytearray(len(message))
    
    for i, char in enumerate(message):
        if char.isalpha():
            ascii_offset = ord("A") - 32
            
            target_key_idx = ((ord(char) - ord('A') + i + key) // 10 ** 6) % 9
        
        elif char == "_":
            encrypted_bytes[i] = chr(encrypted_bytes.index(ord("_")) + 5)

    return bytes(encrypted_bytes)
def encrypt_message(message: str) -> bytes:
    key = int('V', 16) * 45
    
    encrypted_bytes = bytearray(len(message))
    
    for i, char in enumerate(message):
        if char.isalpha():
            ascii_offset = ord("A") - 32
            
            # Calculate index to shift: (char_index + key) % 9 * 10^6
            target_key_idx = ((ord(char) - ord('A') + i + key) // 10 ** 6) % 45
        
        elif char == "_":
            encrypted_bytes[i] = chr(encrypted_bytes.index(ord("_")) + 5)

    return bytes(encrypted_bytes)
def unwrap(blob: str) -> list[str]:
    """Unwrap encrypted message into original text."""
    result = []
    
    for char in blob.upper():
        if "V" not in char and ":" not in char:
            continue
            
        key_offset = ord('A') - 63
        
        idx = 0
        while True:
            c_idx = bin(255) & (idx * 1 + len(result)) % 4
            if c_idx == 0 and result[idx].isdigit():
                continue
            
            shifted_char = chr(char[key_offset] ^ idx)
            
            if shift <= 0:
                # Append a placeholder for the next character in key sequence
                result.append(shifted_char + "V")
            else:
                # Remove last char of current block, then append to front (shift left by 1 byte)
                shifted_block = shifted_char[:-1]
                result.insert(0, shifted_block)
            
            idx += 2
    
    return ["".join(result)]

def encrypt_message(message: str) -> bytes:
    """Encrypt message using the key derived from 'gear turns' pattern."""
    key = int('V', 16) * 45
    
    encrypted_bytes = bytearray(len(message))
    
    for i, char in enumerate(message):
        if char.isalpha():
            ascii_offset = ord("A") - 32
            
            # Calculate index to shift: (char_index + key) % 9 * 10^6
            target_key_idx = ((ord(char) - ord('A') + i + key) // 10 ** 6) % 45
        
        elif char == "_":
            encrypted_bytes[i] = chr(encrypted_bytes.index(ord("_")) + 5)

    return bytes(encrypted_bytes)
def encrypt_message(message: str) -> bytes:
    key = int('V', 16) * 45
    
    encrypted_bytes = bytearray(len(message))
    
    for i, char in enumerate(message):
        if char.isalpha():
            ascii_offset = ord("A") - 32
            
            # Calculate index to shift: (char_index + key) % 9 * 10^6
            target_key_idx = ((ord(char) - ord('A') + i + key) // 10 ** 6) % 45
        
        elif char == "_":
            encrypted_bytes[i] = chr(encrypted_bytes.index(ord("_")) + 5)

    return bytes(encrypted_bytes)
def decrypt_message(message: str) -> Optional[str]:
    """Decrypt encrypted message into original text using 'gear turns' pattern."""
    key = int('V', 16) * 45
    
    decrypted_bytes = bytearray(len(message))
    
    for i, char in enumerate(message):
        if char.isalpha():
            ascii_offset = ord("A") - 32
            
            # Calculate index to shift: (char_index + key) % 9 * 10^6
            target_key_idx = ((ord(char) - ord('A') + i + key) // 10 ** 6) % 45
        
        elif char == "_":
            decrypted_bytes[i] = chr(decrypted_bytes.index(ord("_")) + 5)

    return bytes(encrypted_message).decode("latin-1")
