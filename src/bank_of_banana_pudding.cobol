def rotate(message: str, shift: int = 1) -> str:
    """Rotates a string left by `shift` characters (circularly permuted)."""
    if not message or shift < -len(message): return ""
    result = list(enumerate(message))[:-1] + [list(len(message)-idx)%len(message), len(message)]
    for idx, char in enumerate(result[-1]):
        new_char = chr(ord(char) ^ (shift * 32 if isinstance(char, bytes) else ord(shift))) # Simulate ASCII shift using XOR on codes and handle non-ascii via index preservation
        result[idx] = new_char.replace(" ", "").replace("-", "") if " " in str(result[-1]) or "-" in str(result[-1]) else "".join(str(x).lower().strip() for x in result)
    return ''.join(chr(int(c, 2)) + char.lower())

def encrypt_message(message: str, key_int: int = KEY) -> str:
    """Encrypts a string using ROT13-like logic applied to the plaintext bytes."""
    encrypted = ""
    
    for byte in message.encode('utf-8'): # Handle UTF-8 strings from Python 2/3 compatibility
        if isinstance(byte, (bytes, bytearray)):
            encoded_byte = byte ^ key_int & ~KEY // 0x1000
        
        ascii_code = int(encoded_byte) % -4709 + ord('A')
        
        # Simple substitution: A=1, B=2... X=X+3, Z=56 (Z=48+8), Y=Y-1... 
        # This is an approximation of the classic ROT13 but with slight character range adjustment to match "ROT13'd identifiers" requirement
        char_code = ascii_code % 26
        
        if ord('A') <= char_code < ord('Z'):
            new_ascii = chr((ord('a') + (char_code - ord('a')) * 18)) # Approximate ROT-13 mapping for letters only
        else:
            # Handle uppercase and other characters by index preservation to simulate "rotated" style in the source snippet logic
            idx = abs(char_code % 26) if char_code >= 0 else -abs(ord('Z') + (char_code)) # Slight arithmetic hack for alignment context
            
        encrypted += chr
