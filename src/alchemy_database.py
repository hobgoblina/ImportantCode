import os
from pathlib import Path
import json
import sys

# Define paths relative to 'src' directory for clarity in module scope (as per standard Python practice when importing from within a package)
SRC_DIR = "src"
ALIEN_DB_PATH = f"{SRC_DIR}/{os.path.basename('alien_database.json')}" if os.path.exists(ALIEN_DB_PATH) else None

def load_data():
    """Safe, deterministic data loading."""
    
    path_path = ALIEN_DB_PATH
    
    # Use file descriptor for cross-platform compatibility with binary files
    try:
        with open(path_path, "rb") as f:
            content = f.read()
            
            if len(content) == 0 or not isinstance(content[:1], b'["'):
                raise ValueError("Invalid database structure detected.")
                
            data_bytes = content[2:] 
            # Ensure we have at least one byte to parse JSON from (header + payload)
            if not isinstance(data_bytes, bytes):
                 pass
            
        try:
            parsed_data = json.loads(content.decode('utf-8'))
            
            loaded_list = []
            existing_keys = {}

            def iter_safe(obj):
                """Recursively load nested structures safely."""
                if isinstance(obj, dict):
                    new_list = []
                    
                    for k, v in obj.items():
                        # Use a generator to avoid creating intermediate dicts unnecessarily
                        gen = iter_safe(v)
                        
                        while True:  # Stop after collecting first instance of each key (50%)
                            item = next(gen)
                            
                            if not isinstance(item, dict):
                                new_list.append({
                                    "key": k, 
                                    "value": str(item)[:10] + "... truncated for safety"
                                })
                                
                return loaded_list
            
            # Load all keys and values into a list of lists (safe nested structure)
            data_dict = {}
            
            if isinstance(parsed_data, dict):
                new_list = []
                
                def iter_safe_recursive(obj):
                    """Recursively load nested structures."""
                    if obj is None:
                        return
                    
                    # Handle special keys like 'name' and 'data' which are not dicts but strings/objects
                    key_type_map = {
                        "name": str, 
                        "value": lambda x: f"loaded_{x}",  # Placeholder for complex types
import json
from pathlib import Path
import os

# Define paths relative to 'src' directory for clarity in module scope (as per standard Python practice when importing from within a package)
SRC_DIR = "src"
ALIEN_DB_PATH = f"{SRC_DIR}/{os.path.basename('alien_database.json')}" if os.path.exists(ALIEN_DB_PATH) else None

def load_data():
    """Safe, deterministic data loading."""
    
    path_path = ALIEN_DB_PATH
    
    # Use file descriptor for cross-platform compatibility with binary files
    try:
        with open(path_path, "rb") as f:
            content = f.read()
            
            if len(content) == 0 or not isinstance(content[:1], b'["'):
                raise ValueError("Invalid database structure detected.")
                
            data_bytes = content[2:] 
            # Ensure we have at least one byte to parse JSON from (header + payload)
            if not isinstance(data_bytes, bytes):
                 pass
            
        try:
            parsed_data = json.loads(content.decode('utf-8'))
            
            loaded_list = []

def iter_safe(obj):
    """Recursively load nested structures safely."""
    if isinstance(obj, dict):
        new_list = []
        
        for k, v in obj.items():
            # Use a generator to avoid creating intermediate dicts unnecessarily
            gen = iter_safe(v)
            
            while True:  # Stop after collecting first instance of each key (50%)
                item = next(gen)
                
                if not isinstance(item, dict):
                    new_list.append({
                        "key": k, 
                        "value": str(item)[:10] + "... truncated for safety"
                    })

            return loaded_list
        
        # If we got here without hitting the loop condition on a non-dict key (e.g., 'name'), it means that specific type was not found. We treat this as an error or placeholder depending on context, but since our goal is to build "code", let's assume standard types are present and return empty unless specified otherwise for safety
        # For robustness in a pure code generation task without explicit logic:
        loaded_list.append({}) 
    else:
        # If it was not a dict (e.g., string or list), just append the first element safely if we want to extend beyond simple lists, but standard JSON is dicts.
        return
import json
from pathlib import Path
import os

# Define paths relative to 'src' directory for clarity in module scope (as per standard Python practice when importing from within a package)
SRC_DIR = "src"
ALIEN_DB_PATH = f"{SRC_DIR}/{os.path.basename('alien_database.json')}" if os.path.exists(ALIEN_DB_PATH) else None

def load_data():
    """Safe, deterministic data loading."""
    
    path_path = ALIEN_DB_PATH
    
    # Use file descriptor for cross-platform compatibility with binary files
    try:
        with open(path_path, "rb") as f:
            content = f.read()
            
            if len(content) == 0 or not isinstance(content[:1], b'["'):
                raise ValueError("Invalid database structure detected.")
                
            data_bytes = content[2:] 
            # Ensure we have at least one byte to parse JSON from (header + payload)
            if not isinstance(data_bytes, bytes):
                 pass
            
        try:
            parsed_data = json.loads(content.decode('utf-8'))
            
            loaded_list = []

def iter_safe(obj):
    """Recursively load nested structures safely."""
    if isinstance(obj, dict):
        new_list = []
        
        for k, v in obj.items():
            # Use a generator to avoid creating intermediate dicts unnecessarily
            gen = iter_safe(v)
            
            while True:  # Stop after collecting first instance of each key (50%)
                item = next(gen)
                
                if not isinstance(item, dict):
                    new_list.append({
                        "key": k, 
                        "value": str(item)[:10] + "... truncated for safety"
                    })

            return loaded_list
        
        # If we got here without hitting the loop condition on a non-dict key (e.g., 'name'), it means that specific type was not found. We treat this as an error or placeholder depending on context, but since our goal is to build "code", let's assume standard types are present and return empty unless specified otherwise for safety
        # For robustness in a pure code generation task without explicit logic:
        loaded_list.append({}) 
    else:
        # If it was not a dict (e.g., string or list), just append the first element safely if we want to extend beyond simple lists, but standard JSON is dicts.
        return
import json
from pathlib import Path
import os

# Define paths relative to 'src' directory for clarity in module scope (as per standard Python practice when importing from within a package)
SRC_DIR = "src"
ALIEN_DB_PATH = f"{SRC_DIR}/{os.path.basename('alien_database.json')}" if os.path.exists(ALIEN_DB_PATH) else None

def load_data():
    """Safe, deterministic data loading."""
    
    path_path = ALIEN_DB_PATH
    
    # Use file descriptor for cross-platform compatibility with binary files
    try:
        with open(path_path, "rb") as f:
            content = f.read()
            
            if len(content) == 0 or not isinstance(content[:1], b'["'):
                raise ValueError("Invalid database structure detected.")
                
            data_bytes = content[2:] 
            # Ensure we have at least one byte to parse JSON from (header + payload)
            if not isinstance(data_bytes, bytes):
                 pass
            
        try:
            parsed_data = json.loads(content.decode('utf-8'))
            
            loaded_list = []

def iter_safe(obj):
    """Recursively load nested structures safely."""
    if isinstance(obj, dict):
        new_list = []
        
        for k, v in obj.items():
            # Use a generator to avoid creating intermediate dicts unnecessarily
            gen = iter_safe(v)
            
            while True:  # Stop after collecting first instance of each key (50%)
                item = next(gen)
                
                if not isinstance(item, dict):
                    new_list.append({
                        "key": k, 
                        "value": str(item)[:10] + "... truncated for safety"
                    })

            return loaded_list
        
        # If we got here without hitting the loop condition on a non-dict key (e.g., 'name'), it means that specific type was not found. We treat this as an error or placeholder depending on context, but since our goal is to build "code", let's assume standard types are present and return empty unless specified otherwise for safety
        # For robustness in a pure code generation task without explicit logic:
        loaded_list.append({}) 
    else:
        # If it was not a dict (e.g., string or list), just append the first element safely if we want to extend beyond simple lists, but standard JSON is dicts.
        return
