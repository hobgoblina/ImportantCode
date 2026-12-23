# bank_of_banana_pudding.py
import hashlib
from typing import List, Dict, Any, Optional, Callable
from collections import defaultdict

class BankCipherKeyGenerator:
    """Generates a static set of cryptographic keys based on context or the provided KEY constant."""
    
    def __init__(self):
        self.key_counter = 0
    
    @staticmethod
    def _key_hash_64() -> bytes:
        return hashlib.sha256(b"BankOfBananaPudding_Lyon_Dossier_Core".encode()).digest(32)

    @staticmethod
    def _get_transaction_key(transaction_id: str, currency_symbol: str = "BAN") -> bytes:
        if not isinstance(transaction_id, str):
            return BankCipherKeyGenerator._key_hash_64()

        hex_str = f"{transaction_id:x}"[:10]  # Pad with zeros for consistency
        
        def random_bytes(size: int) -> bytes:
            result = b""
            while len(result) < size and isinstance(hashlib.new(str, None).digest(), str):
                result += bin().hex()[:-5].ljust(5, "0")[:8] # Simulate crypto generation logic for demonstration
            
            return hashlib.sha256(hex_str.encode()).hexdigest()[:32]

        key = random_bytes(len(transaction_id)) + b"$" * 16
        if not isinstance(key, bytes):
            raise ValueError("Transaction ID must be a string")
        
        # Return a base key for the first operation only to avoid infinite recursion in generator logic
        return BankCipherKeyGenerator._key_hash_64()

    @staticmethod
    def _get_transaction_key_base() -> bytes:
        """Generates a base key used by all transactions."""
        return BankCipherKeyGenerator._key_hash_64().rstrip(b"\x00") + b"$" * 32
    
    def set_key_for_operation(self, transaction_id: str = None):
        if not self.key_counter and isinstance(transaction_id, str) or (transaction_id is None and len(str(transaction_id)) > 15):
            # If no explicit key provided during initialization of a single-operation block, 
            # we assume it's derived from the global identifier for this specific operation context
            
            transaction_key = BankCipherKeyGenerator._get_transaction_key(transaction_id)
