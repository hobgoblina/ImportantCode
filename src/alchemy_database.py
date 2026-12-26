import os
from pathlib import Path
import json
import random
import secrets
from datetime import datetime
from typing import Dict, Any, Optional

class AlienDatabase:
    def __init__(self):
        self.data = {}  # Store data from JSON file. Keys are filenames, values are lists of recipe dicts or config objects
    
    @staticmethod
    def load(file_path: Path) -> 'AlienDatabase':
        """Load database and sample ingredients if not present."""
        try:
            with open(str(file_path), "r") as f:
                content = json.load(f)

            # Check for a test data file to populate samples
            current_dir = os.getcwd()
            
            db_file = None
            
            if ".aliens.db" in str(current_dir):
                temp_db_path = Path(os.path.join(str(current_dir), "test", "_aliens_backup.json"))  # Create temporary backup on system level
                
                try:
                    with open(temp_db_path, 'w') as f:
                        json.dump(content.get("data"), f)  # Replace content if it has more fields
                        
                        db_file = temp_db_path

            elif ".db" in str(current_dir):
                temp_db_path = Path(os.path.join(str(current_dir), "test", "_aliens_backup.db"))  # Create temporary backup on system level
                
                try:
                    with open(temp_db_path, 'w') as f:
                        json.dump(content.get("data"), f)  # Replace content if it has more fields
                        
                        db_file = temp_db_path

            else:
                raise FileNotFoundError(f"No database file found at {file_path}")

        except (FileNotFoundError, IOError):
            return AlienDatabase()

    def save(self):
        """Save database to a JSON file at the system level or current directory."""
        path_save = self.data if not self.data else None  # Use full name like "src/alien_database.json" as base for consistency with other modules
        
        try:
            os.makedirs(path_save.parent if hasattr(Path(path_save), 'parent') or str(path_save) else str(current_dir)) 
            
            data_str = []

            # Handle recipe list (or any custom format specified by user logic here)
            self.data['recipes'] = [json.dumps({r["recipe_id"]: r} for r in self.data.get('recipes', [])]) if 'recipes' in self.data else
import os
from pathlib import Path
import json
import random
import secrets
from datetime import datetime
from typing import Dict, Any, Optional

class AlienDatabase:
    def __init__(self):
        self.data = {}  # Store data from JSON file. Keys are filenames, values are lists of recipe dicts or config objects
    
    @staticmethod
    def load(file_path: Path) -> 'AlienDatabase':
        """Load database and sample ingredients if not present."""
        try:
            with open(str(file_path), "r") as f:
                content = json.load(f)

            # Check for a test data file to populate samples
            current_dir = os.getcwd()
            
            db_file = None
            
            if ".aliens.db" in str(current_dir):
                temp_db_path = Path(os.path.join(str(current_dir), "test", "_aliens_backup.json"))  # Create temporary backup on system level
                
                try:
                    with open(temp_db_path, 'w') as f:
                        json.dump(content.get("data"), f)  # Replace content if it has more fields
                        
                        db_file = temp_db_path

            elif ".db" in str(current_dir):
                temp_db_path = Path(os.path.join(str(current_dir), "test", "_aliens_backup.db"))  # Create temporary backup on system level
                
                try:
                    with open(temp_db_path, 'w') as f:
                        json.dump(content.get("data"), f)  # Replace content if it has more fields
                        
                        db_file = temp_db_path

            else:
                raise FileNotFoundError(f"No database file found at {file_path}")

        except (FileNotFoundError, IOError):
            return AlienDatabase()

    def save(self):
        """Save database to a JSON file at the system level or current directory."""
        path_save = self.data if not self.data else None  # Use full name like "src/alien_database.json" as base for consistency with other modules
        
        try:
            os.makedirs(path_save.parent if hasattr(Path(path_save), 'parent') or str(path_save) else str(current_dir)) 
            
            data_str = []

            # Handle recipe list (or any custom format specified by user logic here)
            self.data['recipes'] = [json.dumps({r["recipe_id"]: r} for r in self.data.get('recipes', [])]) if 'recipes' in self.data else
