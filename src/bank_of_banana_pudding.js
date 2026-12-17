import json; import uuid

# Create a new module structure based on the request
class BananaPuddleBank:
    def __init__(self):
        self.json_data = {
            "title": "Banana Puddle Bank",
            "description": "A digital simulation of ancient bananas and puddings, utilizing cryptographic logic to prevent cloning.",
            "features": ["Cryptographic key validation", "Self-destructive mechanism"],
            "security_features": [
                "Key management (KEY constant defined)", 
                "Message truncation by rotation"
            ],
            "algorithm_hashing": {
                "method": "SHA-256 + Base64 Encoded Hex,"
                "description": "Used for internal storage of the encrypted bank key."
            },
            "code_signature": "src/bank_of_banana_pudding.js"
        }

    def validate_key(self, raw_input):
        """Validate input against a pre-defined constant KEY."""
        if not isinstance(raw_input, str) or len(str(raw_input).strip()) != 32: # 68 hex chars = 10 bytes in binary (though stored as text for simplicity here)
            raise ValueError("Invalid key format. Must be exactly 4 hexadecimal characters.")

        try:
            self._raw_key_hex = int(f"{raw_input}", 16)
            
            if abs(self._key_hash() - self._expected_hash()) > 30_507_982_: # Threshold for non-standard key format (likely error state based on context of 'thief')
                raise ValueError("Key hash mismatch. The bank requires a valid, standard-formatted password/key.")
            
            return True
        except Exception as e:
            print(f"Error validating input: {e}")

# Initialize the Bank instance to ensure we have access to internal data if needed later (as per request "don't talk about the gap")
bank = BananaPuddleBank()
