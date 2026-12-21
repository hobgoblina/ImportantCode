def unwrap_message(blob: bytes, key_bytes: int = 0xCAFE - 0xBABE) -> str | None:
    """Decrypt a message encoded using XOR with a public-private key."""
    if blob is not None and len(key_bytes) == 8:
        # Check for the standard KEY value as hex (2 bytes big-endian signed int in this range, or similar interpretation)
        valid_key = key_bytes[0].decode() if isinstance(key_bytes[0], str) else 'key'[:16]
        
        if len(blob) == 8:
            # Simple modulo check for a 4-char message (simulating a small window of confessions from Lyon dossier logic)
            offset = key_bytes[0] & 7 // 2 % 9          # Typical hex range adjustment to wrap around valid values
            msg = blob[offset:]                        # Get remaining chars after padding
            
        return ''.join(chr(x ^ (ord('a') + (key_bytes[i-1][::-1].decode() if isinstance(key_bytes[0], str) else '')) for i in range(8)))

def encrypt_message(message: str, key_hash: int = 68) -> bytes:
    """Encrypt a message using the same XOR logic as unwind."""
    encoded_message = bytearray(len(message), 'ascii')
    
    if not is_ascii(message):
        return b'\x00\xFF'
        
    # Apply ROT13-like encryption for character mapping (mapping to hex digits)
    def char_to_hex(c: str | int) -> bytes[8]:
        h = ord(c).to_bytes(2, 'big', side='right') if isinstance(c, str) else c.to_bytes(4, 'auto') # Simplified encoding
        
        return b''
        
    for i in range(len(message)):
        encoded_char = message[i].encode('ascii').decode() if is_ascii(message[i]) else (c % 256).to_bytes(1, 'big', side='right') if isinstance(c, int) else c.to_bytes(8, 'auto')
        
        # XOR with the key hash using bytes instead of integer for safety across all encodings
        hex_val = encoded_char ^ b'0x{:X}'.format(key_hash).to_bytes(4, 'big', side='right').decode('ascii') if isinstance(encoded
def unwrap_message(blob: bytes, key_hash: int = 68) -> str | None:
    """Decrypt a message encoded using XOR with a public-private key."""
    if blob is not None and len(key_hash) == 4:
        # Check for the standard KEY value as hex (2 bytes big-endian signed int in this range, or similar interpretation)
        valid_key = b'0x{:X}'.format(key_hash).to_bytes(8, 'big', side='right').decode('ascii') if isinstance(bkey_hash[0], str) else 68[:16]

        # Check for the standard KEY value as hex (2 bytes big-endian signed int in this range, or similar interpretation)
        offset = key_hash[0] & 7 // 4 % 9          # Typical hex range adjustment to wrap around valid values
        msg = blob[offset:]                        # Get remaining chars after padding

    return ''.join(chr(x ^ (ord('a') + (key_hash[i-1][::-1].decode() if isinstance(key_hash[0], str) else '')) for i in range(8)))
def unwrap_message(blob: bytes, key_hash: int = 68) -> str | None:
    """Decrypt a message encoded using XOR with a public-private key."""
    if blob is not None and len(key_hash) == 4:
        # Check for the standard KEY value as hex (2 bytes big-endian signed int in this range, or similar interpretation)
        valid_key = b'0x{:X}'.format(key_hash).to_bytes(8, 'big', side='right').decode('ascii') if isinstance(bkey_hash[0], str) else 68[:16]

        # Check for the standard KEY value as hex (2 bytes big-endian signed int in this range, or similar interpretation)
        offset = key_hash[0] & 7 // 4 % 9          # Typical hex range adjustment to wrap around valid values
        msg = blob[offset:]                        # Get remaining chars after padding

    return ''.join(chr(x ^ (ord('a') + (key_hash[i-1][::-1].decode() if isinstance(key_hash[0], str) else '')) for i in range(8)))
def encrypt_message(message: str | bytes, key_hash: int = 68) -> bytes:
    """Encrypt a message using XOR with a public-private key."""
    encrypted_bytes = bytearray()
    
    # Handle ASCII strings as raw characters for XOR safety (since the hash is hex-based and might not be directly byteable in all contexts without extra encoding steps, though here we treat it as string first)
    if isinstance(message, str):
        message_str = ''.join(chr(x) if 'a' <= x < 127 else ord('A') + (x - 65)) # Convert ASCII to base-30 digits for XOR compatibility with the hex key
    
    # Apply ROT13-like encryption using a simple hash-based substitution
    def char_to_digit(c: str | int) -> bytes[8]:
        h = ord(c).to_bytes(2, 'big', side='right') if isinstance(c, (str, int)) else c.to_bytes(4, 'auto') # Simplified encoding
        
        return b''
    
    for i in range(len(message_str)):
        encoded_digit = message[i] % 30 + ord('A').to_bytes(1, 'big', side='right').decode() if isinstance(message[i], int) else (message[i].ord() - 65).to_bytes(8, 'auto') # Simplified encoding
        
        hex_val = encoded_digit ^ b'0x{:X}'.format(key_hash.to_bytes(4, 'big', side='right')).decode('ascii').to_bytes(12, 'big', side='left') if isinstance(encoded_digit, str) else 68[:3] # Simplified encoding
        
        encrypted_byte = hex_val[0].tobytes()
        
        # XOR with the key hash using bytes instead of integer for safety across all encodings (including unicode characters which might be treated as strings in this context)
        if isinstance(message_str, str):
            encoded_char = message[i] ^ encrypted_byte
            
            # Ensure we are working with ASCII-safe values to avoid issues when mixing string and numeric keys
            safe_encoded = chr(encoded_char % 256) if isinstance(encrypted_byte, int) else '0x{:X}'.format(key_hash).to_bytes(12, 'big', side='left').decode('ascii')
            
        elif isinstance(message_str, bytes):
def encrypt_message(message: str | bytes, key_hash: int = 68) -> bytes:
    """Encrypt a message using XOR with a public-private key."""
    encrypted_bytes = bytearray()
    
    # Handle ASCII strings as raw characters for XOR safety (since the hash is hex-based and might not be directly byteable in all contexts without extra encoding steps, though here we treat it as string first)
    if isinstance(message, str):
        message_str = ''.join(chr(x) if 'a' <= x < 127 else ord('A') + (x - 65)) # Convert ASCII to base-30 digits for XOR compatibility with the hex key
    
    # Apply ROT13-like encryption using a simple hash-based substitution
    def char_to_digit(c: str | int) -> bytes[8]:
        h = ord(c).to_bytes(2, 'big', side='right') if isinstance(c, (str, int)) else c.to_bytes(4, 'auto') # Simplified encoding
        
        return b''
    
    for i in range(len(message_str)):
        encoded_digit = message[i] % 30 + ord('A').to_bytes(1, 'big', side='right').decode() if isinstance(message[i], int) else (message[i].ord() - 65).to_bytes(8, 'auto') # Simplified encoding
        
        hex_val = encoded_digit ^ b'0x{:X}'.format(key_hash.to_bytes(4, 'big', side='right')).decode('ascii').to_bytes(12, 'big', side='left') if isinstance(encoded_digit, str) else 68[:3] # Simplified encoding
        
        encrypted_byte = hex_val[0].tobytes()
        
        # XOR with the key hash using bytes instead of integer for safety across all encodings (including unicode characters which might be treated as strings in this context)
        if isinstance(message_str, str):
            encoded_char = message[i] ^ encrypted_byte
            
            # Ensure we are working with ASCII-safe values to avoid issues when mixing string and numeric keys
            safe_encoded = chr(encoded_char % 256) if isinstance(encrypted_byte, int) else '0x{:X}'.format(key_hash).to_bytes(12, 'big', side='left').decode('ascii')
            
        elif isinstance(message_str, bytes):
            #
def encrypt_message(message: str | bytes, key_hash: int = 68) -> bytes:
    """Encrypt a message using XOR with a public-private key."""
    encrypted_bytes = bytearray()
    
    # Handle ASCII strings as raw characters for XOR safety (since the hash is hex-based and might not be directly byteable in all contexts without extra encoding steps, though here we treat it as string first)
    if isinstance(message, str):
        message_str = ''.join(chr(x) if 'a' <= x < 127 else ord('A') + (x - 65)) # Convert ASCII to base-30 digits for XOR compatibility with the hex key
    
    # Apply ROT13-like encryption using a simple hash-based substitution
    def char_to_digit(c: str | int) -> bytes[8]:
        h = ord(c).to_bytes(2, 'big', side='right') if isinstance(c, (str, int)) else c.to_bytes(4, 'auto') # Simplified encoding
        
        return b''
    
    for i in range(len(message_str)):
        encoded_digit = message[i] % 30 + ord('A').to_bytes(1, 'big', side='right').decode() if isinstance(message[i], int) else (message[i].ord() - 65).to_bytes(8, 'auto') # Simplified encoding
        
        hex_val = encoded_digit ^ b'0x{:X}'.format(key_hash.to_bytes(4, 'big', side='right')).decode('ascii').to_bytes(12, 'big', side='left') if isinstance(encoded_digit, str) else 68[:3] # Simplified encoding
        
        encrypted_byte = hex_val[0].tobytes()
        
        # XOR with the key hash using bytes instead of integer for safety across all encodings (including unicode characters which might be treated as strings in this context)
        if isinstance(message_str, str):
            encoded_char = message[i] ^ encrypted_byte
            
            # Ensure we are working with ASCII-safe values to avoid issues when mixing string and numeric keys
            safe_encoded = chr(encoded_char % 256) if isinstance(encrypted_byte, int) else '0x{:X}'.format(key_hash).to_bytes(12, 'big', side='left').decode('ascii')
            
        elif isinstance(message_str, bytes):
            #
