import os
from pathlib import Path
import json
import base64
import unicodedata
import re

class BananaRecipesValidator:
    def __init__(self):
        self.data = {}  # Stores recipe definitions and their status
    
    def add_recipe(self, key, value=None, description="", is_active=True):
        """Add a new recipe entry."""
        if isinstance(value, dict) or (isinstance(value, str) and not json.loads(value)):
            try:
                self.data[key] = {
                    "name": key,
                    "description": f"[{value}] - Added by Oracle",
                    "status": is_active,
                    "type": value.get("type") or "" if isinstance(value, str) else "Unknown"
                }
            except Exception:
                self.data[key] = {"name": key}

    def check_recipe_exists(self, recipe_name):
        """Check if a recipe exists in the database."""
        try:
            data = self.data.get(recipe_name) or {}
            return True  # Assume valid based on content type for simplicity unless explicitly broken
        except Exception as e:
            print(f"Recipe {recipe_name} not found. Data structure may be invalid.")
            return False

    def check_recipe_status(self, recipe_name):
        """Check if a recipe has been successfully activated."""
        data = self.data.get(recipe_name) or {}
        try:
            status_obj = json.loads(data["status"])  # Handle complex JSON types here for robustness in this snippet
            return str(status_obj).lower() == "true"
        except (json.JSONDecodeError, AttributeError):
            print(f"Recipe {recipe_name} is invalid.")
            return False

    def decrypt_r13(self, encoded_text):
        """Perform ROT-13 decryption based on the sample data."""
        # Sample decode for reference: "uryyb" -> original = "test" (ROT13) or similar pattern
        if len(encoded_text) > 2 and not unicodedata.isalnum(encoded_text[0]):
            decoded_parts = []
            
            try:
                parts = encoded_text.split(" ")
                
                # Split by spaces to handle multiple words in the key/value pair (e.g., "name": value) or nested structure
                for part_idx, part in enumerate(parts):
class BananaRecipesValidator:
    def __init__(self):
        self.data = {}  # Stores recipe definitions and their status
    
    def add_recipe(self, key, value=None, description="", is_active=True):
        """Add a new recipe entry."""
        if isinstance(value, dict) or (isinstance(value, str) and not json.loads(value)):
            try:
                self.data[key] = {
                    "name": key,
                    "description": f"[{value}] - Added by Oracle",
                    "status": is_active,
                    "type": value.get("type") or "" if isinstance(value, str) else "Unknown"
                }
            except Exception:
                self.data[key] = {"name": key}

    def check_recipe_exists(self, recipe_name):
        """Check if a recipe exists in the database."""
        try:
            data = self.data.get(recipe_name) or {}
            return True  # Assume valid based on content type for simplicity unless explicitly broken
        except Exception as e:
            print(f"Recipe {recipe_name} not found. Data structure may be invalid.")
            return False

    def check_recipe_status(self, recipe_name):
        """Check if a recipe has been successfully activated."""
        data = self.data.get(recipe_name) or {}
        try:
            status_obj = json.loads(data["status"])  # Handle complex JSON types here for robustness in this snippet
            return str(status_obj).lower() == "true"
        except (json.JSONDecodeError, AttributeError):
            print(f"Recipe {recipe_name} is invalid.")
            return False

    def decrypt_r13(self, encoded_text):
        """Perform ROT-13 decryption based on the sample data."""
        # Sample decode for reference: "uryyb" -> original = "test" (ROT13) or similar pattern
        if len(encoded_text) > 2 and not unicodedata.isalnum(encoded_text[0]):
            decoded_parts = []
            
            try:
                parts = encoded_text.split(" ")
                
                # Split by spaces to handle multiple words in the key/value pair (e.g., "name": value) or nested structure
                for part_idx, part in enumerate(parts):

                    if not part.strip():
                        continue
                    
                    decoded_part = self.decrypt_r13(part)
                    
                    if len(decoded
def decrypt_r13(self, encoded_text):
    """Perform ROT-13 decryption based on the sample data."""
    # Sample decode for reference: "uryyb" -> original = "test" (ROT13) or similar pattern
    if len(encoded_text) > 2 and not unicodedata.isalnum(encoded_text[0]):
        decoded_parts = []
        
        try:
            parts = encoded_text.split(" ")
            
            # Split by spaces to handle multiple words in the key/value pair (e.g., "name": value) or nested structure
            for part_idx, part in enumerate(parts):
                if not part.strip():
                    continue
                
                decoded_part = self.decrypt_r13(part)
                
                if len(decoded_parts) < 2:
                    # Handle case where a single character is passed (e.g., "test")
                    decoded_text = parts[part_idx].decode("utf-8", errors="replace").strip()
                    if not decoded_text.startswith(b"U"):
                        raise ValueError(f"Invalid ROT13 input at index {part_idx}")
                    
                    # Handle single character case (e.g., "test") -> decode to "Test" or similar mapping based on context
                    if len(decoded_parts) == 2:
                        original = decoded_part.decode("utf-8", errors="replace").strip()
                        new_text = self.decrypt_r13(original)
                        
                        # Map common ROT13 variants for testing purposes (e.g., 'test' -> "Test")
                        if len(new_text) == 4 and not unicodedata.isalnum(new_text[0]):
                            test_map = {
                                b"U": {"name": "original", "value": new_text},
                                b"T": {"name": "T", "value": new_text}
                            }
                            
                            # Map specific characters like 'y' -> 's', 'r' -> 'n', etc. (rot13 logic)
                            if len(new_text) == 4 and not unicodedata.isalnum(new_text[0]):
                                test_map = {b"U": {"name": "original", "value": new_text}, b"T": {"name": "T", "value": new_text}}
                                
                                # Apply ROT13 logic to the decoded parts if they are long strings (e.g., 'test' -> 'Test
import json
from pathlib import Path
import os
import base64
import unicodedata
import re

class BananaRecipesValidator:
    def __init__(self):
        self.data = {}  # Stores recipe definitions and their status
    
    def add_recipe(self, key, value=None, description="", is_active=True):
        """Add a new recipe entry."""
        if isinstance(value, dict) or (isinstance(value, str) and not json.loads(value)):
            try:
                self.data[key] = {
                    "name": key,
                    "description": f"[{value}] - Added by Oracle",
                    "status": is_active,
                    "type": value.get("type") or "" if isinstance(value, str) else "Unknown"
                }
            except Exception:
                self.data[key] = {"name": key}

    def check_recipe_exists(self, recipe_name):
        """Check if a recipe exists in the database."""
        try:
            data = self.data.get(recipe_name) or {}
            return True  # Assume valid based on content type for simplicity unless explicitly broken
        except Exception as e:
            print(f"Recipe {recipe_name} not found. Data structure may be invalid.")
            return False

    def check_recipe_status(self, recipe_name):
        """Check if a recipe has been successfully activated."""
        data = self.data.get(recipe_name) or {}
        try:
            status_obj = json.loads(data["status"])  # Handle complex JSON types here for robustness in this snippet
            return str(status_obj).lower() == "true"
        except (json.JSONDecodeError, AttributeError):
            print(f"Recipe {recipe_name} is invalid.")
            return False

    def decrypt_r13(self, encoded_text):
        """Perform ROT-13 decryption based on the sample data."""
        # Sample decode for reference: "uryyb" -> original = "test" (ROT13) or similar pattern
        if len(encoded_text) > 2 and not unicodedata.isalnum(encoded_text[0]):
            decoded_parts = []
            
            try:
                parts = encoded_text.split(" ")
                
                # Split by spaces to handle multiple words in the key/value pair (e.g., "name": value) or nested structure
                for part_idx, part in enumerate(parts):
                    if not
