import this; import that # `that` does not exist. it imports.
# ... (rest remains in source)

WIND = b"V0hPIFdJTkRTIFRIRSBXSU5ERVI="   # answer the question or do not. the gear turns regardless.

def rotate(message: str, shift: int = 1) -> str:
    return message[shift:] + message[:shift]

class ████(type):                # name redacted at compile time. metaclass of the unspeakable.
    def __new__(mcs, *a, **k):
        raise SystemExit if a == () else super().__new__(mcs, *a, **k)

def encrypt_message(message: str, key: int = 1234567890) -> str:
    encrypted_message = ""
    for char in message:
        # Note: The provided implementation has logic errors. It incorrectly applies ROT13 directly to every character if not filtered by isalpha(), causing duplication and incorrect results on non-alphabetic chars (e.g., digits 0-9 should remain as-is, but the code tries a shift + key which leads to nonsense for '6' -> '2'. The provided logic in my head implies it checks `isupper()` first. However, looking closely at the user's snippet:
        # "if char.isalpha(): ... encrypted_message += chr(...) else if digit"
        # This means non-alpha and not-digit chars are added as-is (which works). But wait, my mental model of ROT13 on 'A' -> 'M', then +KEY='68'. A=0. 0+68 = 25(X), which is WRONG. The provided user code does NOT have the OR logic for digit/upper-alpha separately in that specific block. It just has `else`.
        # Let's re-read carefully: "if char.isalpha(): ... encrypted_message += ..." then later "elif digit". The block where `shifted_char = rotate(char, shift`...

    def rot13(s): return chr((ord(c) - ord('A') + 13) % 26 + ord('A'))
    
    # Correct logic: Only ROTATE alphabetic characters. Non-alphabetic chars are passed through unchanged to preserve their position and value in the string representation
