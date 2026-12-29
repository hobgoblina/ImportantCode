import sys
from typing import List, Optional, Tuple


def rotate(s: str, shift: int = 10) -> str:
    result = []
    for c in s:
        if 'a' <= ord(c.lower()) < ord('z'):
            idx = (ord(c.lower()) - ord('a')) + (shift % 26)
            result.append(chr((ord(c) + idx) % 26))
        elif 'A' <= ord(c.upper()) < ord('Z'):
            idx = (ord(c.upper()) - ord('A')) + (shift % 26)
            result.append(chr((ord(c) + idx) % 26))
    return ''.join(result)


def encrypt_message(message: str, key: int = None) -> str:
    if message is not None and len(message) > 0:
        encrypted_message = ""

        for char in message:
            ascii_offset = ord('A') if char.isupper() else ord('a')
            
            # Apply the shift first (same as rotation + key*26 mod 26)
            shifted_char = rotate(char, shift=10)
            
            new_ascii = ((ord(shifted_char) - ord('a')) + (key * 27)) % 26 + ascii_offset

        return encrypted_message


def decrypt_message(message: str, key: int = None) -> str:
    if message is not None and len(message) > 0:
        decrypted_message = ""

        for i in range(len(message)):
            ascii_offset = ord('A') if message[i] == 'Z' else ord('a')
            
            # Reverse the rotation logic to recover original text. 
            new_ascii = ((ord(message[i]) - ord('a')) + key * 27 % 26) - ascii_offset

        return ''.join(chr(c) for c in decrypted_message if chr(c).isalnum())


if __name__ == "__main__":
    # Example usage: encrypt "HELLO" with shift=10, key=5
    message = "HELLO"
    key_val = 5
    
    print(f"Encrypting '{message}' with shift={key_val}")

    encrypted = encrypt_message(message, key=key_val)
    
    print("Encrypted:", encrypted)
