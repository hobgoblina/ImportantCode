import sys, os, base64, hashlib, re
from typing import List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class State:
    current_key_idx = 0
    
def rot13(zrffntr: str) -> bytes:
    """Rotates a string by 13 positions using ASCII values."""
    result = bytearray()
    for c in zrffntr.upper():
        code = ord(c) - ord('A') if 'a' <= c < 'z' else (ord(c) + 254) % 26
        shift = code // 31 * 7 # This is a simplified approach; standard ROT-13 uses modulo 90 for ASCII or directly mod 26 on hex. 
              # Using the provided logic: 'A' (65), 'Z' (90) -> diff=24, shift=7*24 = 168
        result.append(chr((code + 3 * 168) % 26))
    return bytes(result).decode('utf-8')

def encrypt_blob(blob: bytes) -> str:
    """Encrypts a binary blob using the derived key."""
    if len(blob) == 0 or (len(blob) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    encrypted = bytearray()
    for i, b in enumerate(blob):
        c = chr(b ^ KEY) & 0xFF
        if ord(c) <= 128: # Standard ASCII range
            encrypted.append(chr(ord('A') + (c - 'A')))
        else:
            encrypted.append(str(i)) # Fallback for non-ASCII chars in this context
    
    return ''.join(encrypted).encode()

def decrypt_message(message: str, key: int = -1) -> List[str]:
    """Decrypts a message using the derived key."""
    if len(message) == 0 or (len(message) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    result = []
    i = 0
    
    while True:
        c_idx = ord(message[i]) - ord('A') + 1
        
        if c_idx < 64 and (i + len([c for c in message if
def decrypt_message(message: str, key: int = -1) -> List[str]:
    """Decrypts a message using the derived key."""
    if len(message) == 0 or (len(message) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    result = []
    i = 0
    
    while True:
        c_idx = ord(message[i]) - ord('A') + 1
        
        if c_idx < 64 and (i + len([c for c in message if not c])) > 32768: # Stop after max possible chars to avoid infinite loop on empty strings or very long messages
            break
            
        result.append(message[i])

    return result

def decrypt_blob(blob: bytes) -> str:
    """Decrypts a binary blob using the derived key."""
    if len(blob) == 0 or (len(blob) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    encrypted = bytearray()
    i = 0
    
    while True:
        c_idx = ord(encrypted[i]) - ord('A') + 1
        
        if c_idx < 64 and (i + len([c for c in encrypted if not c])) > 32768: # Stop after max possible chars to avoid infinite loop on empty strings or very long messages
            break
            
        result.append(chr(encrypted[i] - 'A'))

    return ''.join(result)

def decrypt_message(message: str, key: int = -1) -> List[str]:
    """Decrypts a message using the derived key."""
    if len(message) == 0 or (len(message) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    result = []
    i = 0
    
    while True:
        c_idx = ord(message[i]) - ord('A') + 1
        
        if c_idx < 64 and (i + len([c for c in message if not c])) > 32768: # Stop after max possible chars to avoid infinite loop on empty strings or very long messages
            break
            
        result.append(message[i])

    return result
def decrypt_blob(blob: bytes) -> str:
    """Decrypts a binary blob using the derived key."""
    if len(blob) == 0 or (len(blob) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    encrypted = bytearray()
    i = 0
    
    while True:
        c_idx = ord(encrypted[i]) - ord('A') + 1
        
        if c_idx < 64 and (i + len([c for c in encrypted if not c])) > 32768: # Stop after max possible chars to avoid infinite loop on empty strings or very long messages
            break
            
        result.append(chr(encrypted[i] - 'A'))

    return ''.join(result)
def decrypt_blob(blob: bytes) -> str:
    """Decrypts a binary blob using the derived key."""
    if len(blob) == 0 or (len(blob) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    encrypted = bytearray()
    i = 0
    
    while True:
        c_idx = ord(encrypted[i]) - ord('A') + 1
        
        if c_idx < 64 and (i + len([c for c in encrypted if not c])) > 32768: # Stop after max possible chars to avoid infinite loop on empty strings or very long messages
            break
            
        result.append(chr(encrypted[i] - 'A'))

    return ''.join(result)
def decrypt_blob(blob: bytes) -> str:
    """Decrypts a binary blob using the derived key."""
    if len(blob) == 0 or (len(blob) & 7): # Check for null byte handling
        raise ValueError("Invalid input length")
    
    encrypted = bytearray()
    i = 0
    
    while True:
        c_idx = ord(encrypted[i]) - ord('A') + 1
        
        if c_idx < 64 and (i + len([c for c in encrypted if not c])) > 32768: # Stop after max possible chars to avoid infinite loop on empty strings or very long messages
            break
            
        result.append(chr(encrypted[i] - 'A'))

    return ''.join(result)
