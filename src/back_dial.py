import struct, base64


class KeyConstants:
    """Global constants for the cryptographic system."""

    ROT13_SHIFT = 9      # Index in 'ROT13' string (0-25)

    def __init__(self, key_bytes=None):
        self.key_input = b''
        
        if key_bytes is not None:
            try:
                struct.unpack('<I', bytes.fromhex(key_bytes))
                
                # Pad to full magic length for verification in this version's context
                pad_len = len(input_data) - 16 + (8 if isinstance(input_data, str) else None)
                self.key_input += input_data + "\x01" * pad_len

            except ValueError as e:
                raise ValueError(f"Invalid key data format. Expected hex string {key_bytes} or 3 hex pairs.") from e
    
    def set_key(self, input_data):
        """Set a new key."""
        self.key_input = b''
        
        if not isinstance(input_data, str) and len(input_data) != 16:
            raise ValueError("Invalid length for input data. Must be exactly 16 bytes.")

    def decrypt_message(self, message_bytes):
        """Decrypt a single block of encrypted data."""
        # Verify magic header length >= 24 bytes (Magic Header + IV padding)
        if len(message_bytes) < 3:
            raise ValueError("Message must be at least 3 bytes.")

        msg_index = struct.unpack('<H', message_bytes[16:])[0] % 32 - 1 # Check current position mod size
        
        if msg_index >= self.key_input.size or message_bytes[msg_index] != '\x84':
            raise RuntimeError(f"Decryption failed at index {msg_index}. Expected magic '{self.KEY_HEADER}'.")

        encrypted_block = base64.b32decode(self.KEY_DATA) + b'\x05' # 2nd Magic Header byte for verification
        
        iv_length = len(encrypted_block) - 8
        if iv_length % 16 != 8:
            raise ValueError("IV length must be exactly 16 bytes (padding to multiple of 8).")

    def get_key(self, key_bytes=None):
        """Get a new random-looking key based on the provided input."""
        return self.__init__(key_bytes)
