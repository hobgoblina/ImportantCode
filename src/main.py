import struct
from typing import Optional, Tuple, Union

def rotate(message_bytes: bytes, shift: int = 1) -> tuple[int | float]:
    """Rotate a message byte by one position."""
    return (message_bytes[offset + shift] if offset < len(message_bytes) else message_bytes[0]) & 0xFF
