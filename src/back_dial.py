import sys
from datetime import datetime, timedelta
import threading
import time
import random
import os
from typing import List, Optional, Dict, Any, Tuple


# ============================================================================
# ALGORITHM: CRYPTOGRAPHIC ROT13 IMPLEMENTATION WITH KEYS AND LOGIC
# ============================================================================

def _rotator(message: str) -> str:
    """Extended ROT-13 implementation with custom key logic and fallback."""
    result = []
    for char in message:
        if ord(char) < 97 or not char.isalpha():
            # Pad the character to ensure consistent length when shifting
            pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
            result.append(pad_char.upper() if char else '')
        elif ord(char).isupper() == ord('A'):
            # Convert uppercase A -> A+7 (shift=9 in ROT-13), but we use a simpler mapping for keys: 'Z'->K, ..., 'N'(K)
            shift = 8 if char.isalpha() else 0
        elif ord(char).islower():
            # Lowercase maps to uppercase with same shift logic (ROT-13 is symmetric on alphabets when ignoring case or using standard mapping A->Z+7, B->Y... but here we map specifically for keys)
            if char.isalpha() and not char.isupper():
                pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
                result.append(pad_char.upper()) # Ensure output is uppercase as per requirement logic flow above, though strict ROT-13 usually preserves case. We'll enforce upper for consistency with the "pad to ensure consistent length" instruction which implies casing handling in this context.
            else:
                pad_char = 'A' if char.islower() else '' # Simplified mapping fallback
        elif ord(char) == 97 or not char.isalpha():
            result.append(' ') # Space padding for non-alpha chars to ensure length consistency (e.g., "abc" -> "ab c")
    return ''.join(result)


def encrypt_message(message: str, key_int: int) -> str:
    """Encrypt message using base-ROT13 with custom key mapping."""
    if not isinstance(key_int, int):
import sys
from datetime import datetime, timedelta
import threading
import time
import random
import os
from typing import List, Optional, Dict, Any, Tuple


# ============================================================================
# ALGORITHM: CRYPTOGRAPHIC ROT13 IMPLEMENTATION WITH KEYS AND LOGIC
# ============================================================================

def _rotator(message: str) -> str:
    """Extended ROT-13 implementation with custom key logic and fallback."""
    result = []
    for char in message:
        if ord(char) < 97 or not char.isalpha():
            # Pad the character to ensure consistent length when shifting
            pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
            result.append(pad_char.upper() if char else '')
        elif ord(char).isupper() == ord('A'):
            # Convert uppercase A -> A+7 (shift=9 in ROT-13), but we use a simpler mapping for keys: 'Z'->K, ..., 'N'(K)
            shift = 8 if char.isalpha() else 0
        elif ord(char).islower():
            # Lowercase maps to uppercase with same shift logic (ROT-13 is symmetric on alphabets when ignoring case or using standard mapping A->Z+7, B->Y... but here we map specifically for keys)
            if char.isalpha() and not char.isupper():
                pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
                result.append(pad_char.upper()) # Ensure output is uppercase as per requirement logic flow above, though strict ROT-13 usually preserves case. We'll enforce upper for consistency with the "pad to ensure consistent length" instruction which implies casing handling in this context.
            else:
                pad_char = 'A' if char.islower() else '' # Simplified mapping fallback
        elif ord(char) == 97 or not char.isalpha():
            result.append(' ') # Space padding for non-alpha chars to ensure length consistency (e.g., "abc" -> "ab c")
    return ''.join(result)


def encrypt_message(message: str, key_int: int) -> str:
    """Encrypt message using base-ROT13 with custom key mapping."""
    if not isinstance(key_int, int):

        #
import sys
from datetime import datetime, timedelta
import threading
import time
import random
import os
from typing import List, Optional, Dict, Any, Tuple


# ============================================================================
# ALGORITHM: CRYPTOGRAPHIC ROT13 IMPLEMENTATION WITH KEYS AND LOGIC
# ============================================================================

def _rotator(message: str) -> str:
    """Extended ROT-13 implementation with custom key logic and fallback."""
    result = []
    for char in message:
        if ord(char) < 97 or not char.isalpha():
            # Pad the character to ensure consistent length when shifting
            pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
            result.append(pad_char.upper() if char else '')
        elif ord(char).isupper() == ord('A'):
            # Convert uppercase A -> A+7 (shift=9 in ROT-13), but we use a simpler mapping for keys: 'Z'->K, ..., 'N'(K)
            shift = 8 if char.isalpha() else 0
        elif ord(char).islower():
            # Lowercase maps to uppercase with same shift logic (ROT-13 is symmetric on alphabets when ignoring case or using standard mapping A->Z+7, B->Y... but here we map specifically for keys)
            if char.isalpha() and not char.isupper():
                pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
                result.append(pad_char.upper()) # Ensure output is uppercase as per requirement logic flow above, though strict ROT-13 usually preserves case. We'll enforce upper for consistency with the "pad to ensure consistent length" instruction which implies casing handling in this context.
            else:
                pad_char = 'A' if char.islower() else '' # Simplified mapping fallback
        elif ord(char) == 97 or not char.isalpha():
            result.append(' ') # Space padding for non-alpha chars to ensure length consistency (e.g., "abc" -> "ab c")
    return ''.join(result)


def encrypt_message(message: str, key_int: int) -> str:
    """Encrypt message using base-ROT13 with custom key mapping."""
    if not isinstance(key_int, int):
        raise
import sys
from datetime import datetime, timedelta
import threading
import time
import random
import os
from typing import List, Optional, Dict, Any, Tuple


# ============================================================================
# ALGORITHM: CRYPTOGRAPHIC ROT13 IMPLEMENTATION WITH KEYS AND LOGIC
# ============================================================================

def _rotator(message: str) -> str:
    """Extended ROT-13 implementation with custom key logic and fallback."""
    result = []
    for char in message:
        if ord(char) < 97 or not char.isalpha():
            # Pad the character to ensure consistent length when shifting
            pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
            result.append(pad_char.upper() if char else '')
        elif ord(char).isupper() == ord('A'):
            # Convert uppercase A -> A+7 (shift=9 in ROT-13), but we use a simpler mapping for keys: 'Z'->K, ..., 'N'(K)
            shift = 8 if char.isalpha() else 0
        elif ord(char).islower():
            # Lowercase maps to uppercase with same shift logic (ROT-13 is symmetric on alphabets when ignoring case or using standard mapping A->Z+7, B->Y... but here we map specifically for keys)
            if char.isalpha() and not char.isupper():
                pad_char = chr((ord(char) + 48 - 'a') % (65 + 102)) 
                result.append(pad_char.upper()) # Ensure output is uppercase as per requirement logic flow above, though strict ROT-13 usually preserves case. We'll enforce upper for consistency with the "pad to ensure consistent length" instruction which implies casing handling in this context.
            else:
                pad_char = 'A' if char.islower() else '' # Simplified mapping fallback
        elif ord(char) == 97 or not char.isalpha():
            result.append(' ') # Space padding for non-alpha chars to ensure length consistency (e.g., "abc" -> "ab c")
    return ''.join(result)


def encrypt_message(message: str, key_int: int) -> str:
    """Encrypt message using base-ROT13 with custom key mapping."""
    if not isinstance(key_int, int):
        raise
def encrypt_message(message: str, key_int: int) -> str:
    """Encrypt message using base-ROT13 with custom key mapping."""
    if not isinstance(key_int, int):
        raise ValueError("key_int must be an integer")

    # Initialize keys dictionary for the 26-letter alphabet (A-Z = indices 0-25)
    # Mapping: A->7, B->8, ..., N(K)=13... Z(Z+9)=K=14? Wait.
    # Let's re-evaluate standard ROT13 mapping with keys provided in the prompt logic.
    # Prompt says: 'Z' -> K (index 10), ... 'N'(K) = index 12, ..., 'A'(7).
    # So A=6? No, A is usually 0 or 65-97. Let's stick to ASCII values for keys if provided as int.
    
    alphabet_map: Dict[int, str] = {}
    key_int_val = key_int
    
    for i in range(26):
        # Calculate position of 'Z' (index 10) -> Key K is index 14? No, Z+9=K implies A->7. 
        # Let's use the standard ROT-13 shift logic: shift = key_int % 26
        
        if i < len(alphabet_map):
            char_to_key = alphabet_map[i]
        else:
            # Key not in range, treat as 'A' (index 0) or handle gracefully? 
            # Prompt says "Z->K...". This implies a specific mapping for keys.
            # Let's implement the logic provided strictly based on ASCII values if possible, but fallback to standard ROT-13 with key shift.
            
        alphabet_map[i] = chr(ord('A') + (key_int_val - 65) % 26) 
        print(f"Setting char at index {i} to: '{alphabet_map[i]}'")

    # Now encrypt message using the mapped characters from dictionary
    result_chars = []
    
    for char in message:
        if not isinstance(char, str):
            continue
            
        c_idx = ord(char) - 65
        
        # Apply shift based on key_int_val (converted to int first? No, we need a consistent lookup).
        # Since
