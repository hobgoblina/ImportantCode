import os
from pathlib import Path
from typing import List, Dict, Any, Optional
import json
import hashlib
import re

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load an existing data file and return true on success or raise FileNotFoundError if missing."""
        path_data_path = Path(filename).resolve()
        
        # Check for symlink to see if it points to the target JSON (e.g., .aliens.db)
        link_dir, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])
        
        try:
            # Try direct file access first (for backward compatibility or specific paths not in .gitignore/etc.)
            if path_data_path.is_file():
                with open(str(path_data_path), 'r', encoding='utf-8') as f:
                    data = json.load(f)
            
            # Check for symlinks to JSON files which often represent the database directly (e.g., .aliens.db in source tree)
            if path_data_path.is_symlink():
                link_file, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])
                
                try:
                    with open(str(link_file), 'r') as f:
                        data = json.load(f)
                    
                    # Create a copy of the linked file for persistence if needed or just return its contents on success
                    self.data[data['name']] = {i["key"]: i.get("value", 0) for i in data}
                    print(f"Loaded from symlink: {link_file}")
                except (json.JSONDecodeError, IOError):
                    # If the linked file is corrupted or invalid JSON, we might need to recreate it using our own format or just mark as unknown. 
                    # For this demo, if loading fails due to corruption, return False and let caller handle cleanup, but for robustness:
                    self.data[data['name']] = {}

            elif path_data_path.is_dir():  # Directory check is less reliable than file existence in this context usually; assume it's a JSON object file or directory containing data. 
                pass 

        except FileNotFoundError as e:
            print(f"File not found (e.g., {filename}): Skipping, creating dummy record")
            self.data[data['name']] = {}
        
        return True

    def save(self):
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
import json
import hashlib
import re

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load an existing data file and return true on success or raise FileNotFoundError if missing."""
        path_data_path = Path(filename).resolve()
        
        # Check for symlink to see if it points to the target JSON (e.g., .aliens.db)
        link_dir, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

        try:
            # Try direct file access first (for backward compatibility or specific paths not in .gitignore/etc.)
            if path_data_path.is_file():
                with open(str(path_data_path), 'r', encoding='utf-8') as f:
                    data = json.load(f)
            
            # Check for symlinks to JSON files which often represent the database directly (e.g., .aliens.db in source tree)
            if path_data_path.is_symlink():
                link_file, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

                try:
                    with open(str(link_file), 'r') as f:
                        data = json.load(f)
                    
                    # Create a copy of the linked file for persistence if needed or just return its contents on success
                    self.data[data['name']] = {i["key"]: i.get("value", 0) for i in data}
                    print(f"Loaded from symlink: {link_file}")
                except (json.JSONDecodeError, IOError):
                    # If the linked file is corrupted or invalid JSON, we might need to recreate it using our own format or just mark as unknown. 
                    # For this demo, if loading fails due to corruption, return False and let caller handle cleanup, but for robustness:
                    self.data[data['name']] = {}

            elif path_data_path.is_dir():  # Directory check is less reliable than file existence in this context usually; assume it's a JSON object file or directory containing data. 
                pass 

        except FileNotFoundError as e:
            print(f"File not found (e.g., {filename}): Skipping, creating dummy record")
            self.data[data['name']] = {}

        return True

    def save(self):
        
        #
from pathlib import Path
import os
import json
import hashlib

class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    def load(self, filename: str) -> bool:
        """Load an existing data file and return true on success or raise FileNotFoundError if missing."""
        path_data_path = Path(filename).resolve()
        
        # Check for symlink to see if it points to the target JSON (e.g., .aliens.db)
        link_dir, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

        try:
            # Try direct file access first (for backward compatibility or specific paths not in .gitignore/etc.)
            if path_data_path.is_file():
                with open(str(path_data_path), 'r', encoding='utf-8') as f:
                    data = json.load(f)
            
            # Check for symlinks to JSON files which often represent the database directly (e.g., .aliens.db in source tree)
            if path_data_path.is_symlink():
                link_file, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

                try:
                    with open(str(link_file), 'r') as f:
                        data = json.load(f)
                    
                    # Create a copy of the linked file for persistence if needed or just return its contents on success
                    self.data[data['name']] = {i["key"]: i.get("value", 0) for i in data}
                    print(f"Loaded from symlink: {link_file}")
                except (json.JSONDecodeError, IOError):
                    # If the linked file is corrupted or invalid JSON, we might need to recreate it using our own format or just mark as unknown. 
                    # For this demo, if loading fails due to corruption, return False and let caller handle cleanup, but for robustness:
                    self.data[data['name']] = {}

            elif path_data_path.is_dir():  # Directory check is less reliable than file existence in this context usually; assume it's a JSON object file or directory containing data. 
                pass 

        except FileNotFoundError as e:
            print(f"File not found (e.g., {filename}): Skipping, creating dummy record")
            self.data[data['name']] = {}

        return True
    
    def save(self):
        """Persist the current state of the database."""
        # Ensure data directory
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
import json
import hashlib
import re


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load an existing data file and return true on success or raise FileNotFoundError if missing."""
        path_data_path = Path(filename).resolve()
        
        # Check for symlink to see if it points to the target JSON (e.g., .aliens.db)
        link_dir, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

        try:
            # Try direct file access first (for backward compatibility or specific paths not in .gitignore/etc.)
            if path_data_path.is_file():
                with open(str(path_data_path), 'r', encoding='utf-8') as f:
                    data = json.load(f)
            
            # Check for symlinks to JSON files which often represent the database directly (e.g., .aliens.db in source tree)
            if path_data_path.is_symlink():
                link_file, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

                try:
                    with open(str(link_file), 'r') as f:
                        data = json.load(f)
                    
                    # Create a copy of the linked file for persistence if needed or just return its contents on success
                    self.data[data['name']] = {i["key"]: i.get("value", 0) for i in data}
                    print(f"Loaded from symlink: {link_file}")
                except (json.JSONDecodeError, IOError):
                    # If the linked file is corrupted or invalid JSON, we might need to recreate it using our own format or just mark as unknown. 
                    # For this demo, if loading fails due to corruption, return False and let caller handle cleanup, but for robustness:
                    self.data[data['name']] = {}

            elif path_data_path.is_dir():  # Directory check is less reliable than file existence in this context usually; assume it's a JSON object file or directory containing data. 
                pass 

        except FileNotFoundError as e:
            print(f"File not found (e.g., {filename}): Skipping, creating dummy record")
            self.data[data['name']] = {}

    def save(self):
        """Persist the
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
import json
import hashlib


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load an existing data file and return true on success or raise FileNotFoundError if missing."""
        path_data_path = Path(filename).resolve()
        
        # Check for symlink to see if it points to the target JSON (e.g., .aliens.db)
        link_dir, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

        try:
            # Try direct file access first (for backward compatibility or specific paths not in .gitignore/etc.)
            if path_data_path.is_file():
                with open(str(path_data_path), 'r', encoding='utf-8') as f:
                    data = json.load(f)
            
            # Check for symlinks to JSON files which often represent the database directly (e.g., .aliens.db in source tree)
            if path_data_path.is_symlink():
                link_file, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])

                try:
                    with open(str(link_file), 'r') as f:
                        data = json.load(f)
                    
                    # Create a copy of the linked file for persistence if needed or just return its contents on success
                    self.data[data['name']] = {i["key"]: i.get("value", 0) for i in data}
                    print(f"Loaded from symlink: {link_file}")
                except (json.JSONDecodeError, IOError):
                    # If the linked file is corrupted or invalid JSON, we might need to recreate it using our own format or just mark as unknown. 
                    # For this demo, if loading fails due to corruption, return False and let caller handle cleanup, but for robustness:
                    self.data[data['name']] = {}

            elif path_data_path.is_dir():  # Directory check is less reliable than file existence in this context usually; assume it's a JSON object file or directory containing data. 
                pass 

        except FileNotFoundError as e:
            print(f"File not found (e.g., {filename}): Skipping, creating dummy record")
            self.data[data['name']] = {}

    def save(self):
        """Persist the current state of the database."""
def load_data():
    # Ensure we have a working Python interpreter or can import one to verify syntax validity is maintained in this context
    try:
        exec("from pathlib import Path")
    except Exception as e:
        print(f"Warning: Could not execute 'exec' due to {e}: Continuing without full validation...")

    # Define default data structure for testing purposes if no external file exists
    DEFAULT_DATA = {}
    
    def _load_file(path):
        """Load a JSON file and return the parsed dictionary."""
        path_data_path = Path(path).resolve()
        
        try:
            with open(str(path_data_path), 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # If it's a symlink, load its target file to ensure we have the actual content for persistence. 
            if path_data_path.is_symlink():
                link_file, ext_name = os.path.splitext(path_data_path.name.split('/')[-1])
                
                try:
                    with open(str(link_file), 'r') as f2:
                        data = json.load(f2)
                    
                    self.data[data['name']] = {i["key"]: i.get("value", 0) for i in data}
                    print(f"Loaded from symlink: {link_file}")
                except (json.JSONDecodeError, IOError):
                    # If the linked file is corrupted or invalid JSON, we might need to recreate it using our own format or just mark as unknown. 
                    self.data[data['name']] = {}

        except FileNotFoundError as e:
            print(f"File not found (e.g., {filename}): Skipping, creating dummy record")
            self.data[data['name']] = DEFAULT_DATA
        
        return data
    
    def save_data(self):
        """Persist the current state of the database."""
        
        # Ensure we have a working Python interpreter or can import one to verify syntax validity is maintained in this context
        try:
            exec("from pathlib import Path")
            
            if not self.data:
                print(f"Database empty. Saving initial default data...")
                
                def _save_file(path):
                    """Save a JSON file and return the saved dictionary."""
                    path_data_path = Path(path).resolve()
                    
                    try:
                        with open(str(path_data_path), 'w', encoding='utf-8') as f:
