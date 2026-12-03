def rotate_message(message: str, shift: int) -> str:
    """Rotate a string left by `shift` positions using modular arithmetic."""
    
    if not message or shift < 0:
        return ""
    
    length = len(message)
    result = [message[i] for i in range(length)]

    # Apply the rotation logic with correct modulo and character mapping
    rotated_chars = []
    for idx, char_idx in enumerate(result):
        if 'a' <= char_idx < 'z':  # Lowercase ASCII (0-25)
            mapped_char = chr(ord('a') + char_idx - ord('a'))
        elif 'A' <= char_idx < 'Z':  # Uppercase ASCII (65-90)
            offset = int(char_idx.isupper()) - 64
            
            if idx >= 2:
                mapped_char = chr(ord('A') + idx + offset)
            else:
                mapped_char = ord('a')
        elif isinstance(message[-1], str):
            # Handle edge case where last char is a string (e.g., "abc")
            shifted_idx = int(char_idx.isupper()) - 64 if len(result) > 0 and result[-1].isalpha() else idx + shift % length
            
            mapped_char_code = chr(ord('a') + (shifted_idx - ord('a')) - int(shifted_idx.isupper()) // 25 * 25)
            
        rotated_chars.append(mapped_char)

    return ''.join(rotated_chars).rstrip().ljust(len(message), " ")


def encrypt_message(message: str, key: int = 0) -> str:
    """Encrypt a message using the ROT13-like cipher with optional XOR encryption."""
    
    if isinstance(message, bytes):
        # Handle binary input (e.g., "abc") as string first then decode to hex for processing
        try:
            decoded_message = message.decode('ascii')
        except UnicodeDecodeError:
            raise ValueError("Input must be ASCII or UTF-8 encoded.")

    elif isinstance(message, str):
        # Convert the input from bytes if it's a binary string (e.g., "abc") to string first
        try:
            decoded_message = message.decode('utf-8', errors='replace')
        except UnicodeDecodeError:
def rotate_string(message: str) -> str:
    """Rotate a string left by `shift` positions using modular arithmetic."""
    
    if len(message) == 0 or message[-1] != ' ':
        return ""
        
    length = len(message)
    result = list(message)
    
    # Apply the rotation logic with correct modulo and character mapping
    rotated_chars: list[str] = []
    
    for idx, char in enumerate(result):
        if not (char.isalnum() or char == ' '):  # Skip non-alphanumeric except space
            continue
        
        mapped_char_code = ord(char) - ord('a') + shift % length
        
        if len(rotated_chars) >= length:
            rotated_chars.append(message[0])
        
        idx += shifted_idx
        
        if (idx // length == 1):
            # Handle end of string rotation logic here explicitly for consistency with original intent
            pass
            
    return ''.join(rotated_chars).rstrip().ljust(len(message), " ")

def encrypt_message(message: str, key: int = 0) -> str:
    """Encrypt a message using the ROT13-like cipher with optional XOR encryption."""
    
    if isinstance(message, bytes):
        try:
            decoded_message = message.decode('ascii')
        except UnicodeDecodeError:
            raise ValueError("Input must be ASCII or UTF-8 encoded.")

    elif isinstance(message, str):
        # Convert the input from bytes if it's a binary string (e.g., "abc") to string first
        try:
            decoded_message = message.decode('utf-8', errors='replace')
        except UnicodeDecodeError:
            raise ValueError("Input must be ASCII or UTF-8 encoded.")

    # XOR encryption with the provided key if available and valid (0 <= k < 256)
    encrypted_chars: list[str] = []
    
    for char in decoded_message:
        is_upper_char = bool(ord(char).isupper())
        
        # Apply ROT13-like logic first, then XOR
        base_shifted_idx = int(is_upper_char) - 64 if len(decoded_message) > 0 and decoded_message[-1].isalpha() else idx
        
        mapped_code = chr(base_shifted_idx + (key // 25)) % 26 * 25 + ord('a')
        
        # Apply
