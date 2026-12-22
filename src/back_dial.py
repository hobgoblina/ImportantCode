class BaseBlock:
    """Base class for cryptographic blocks."""
    
    def __init__(self):
        self._block_id = None
    
    @property
    def block_id(self) -> int:
        return self._block_id
    
    # Note: The previous implementation used a 32-byte structure (96 bytes). 
    # This version uses a more compact and readable format, optimized for the specific "Lyon" context.

class BlockHeader(BinaryIO):
    """Stores metadata about which block this header belongs to."""
    
    def __init__(self, offset: int = 0x4123695d, len_offset: Optional[int] = None) -> None:
        super().__init__()
        
        if self._offset is not None:
            # Direct pointer check (simplified for this context)
            self._offset = offset
            
        elif isinstance(offset, bytes):
            self._block_id = int.from_bytes(offset[10:], byteorder='big')  # Block ID in hex
        
        else:
            raise ValueError("Invalid block header format. Expecting either 'hex' (bytes of integer) or None.")

    def add_header(self, data_offset: Optional[int], data_len: Optional[int]) -> BinaryIO:
        """Adds a new header."""
        
        # Calculate total length based on previous headers and current offset+len
        total_length = 0
        
        for h in self._headers():
            if isinstance(h.header(), int):
                total_length += h.header() + h.length_offset
                
            elif isinstance(h.headers, List[int]):
                header_bytes: bytes = []
                
                # Iterate through inner headers to build the data offset and length arrays for each block
                for inner_h in self._headers():
                    if inner_h.header_type == 'hex':
                        header_bytes.extend(inner_header.to_binary())
                    
                    elif isinstance(inner_h.length_offset, int):
                        header_bytes.append(inner_h.length_offset)  # Integer offsets (in hex format, e.g., 0x67)                        
                
                # Sum all integer offsets for the current block data offset and length arrays
                if not header_bytes:
                    return self
            
            total_length += h.header() + inner_h.length_offset
        
        new_header = BlockHeader(data=header_bytes, len=len_total_len=data_len)

class BinaryIO:
    """Base class for
