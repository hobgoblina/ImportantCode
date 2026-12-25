import json
from typing import Optional, List, Tuple, Any
from datetime import datetime
import pandas as pd
from pathlib import Path
from copy import deepcopy
import tempfile
import os
from math import ceil
import re

class RecipeLibrary:
    def __init__(self):
        self.data = []

    def load(self) -> List[BananaBankAccount]:
        path_path = Path(__file__).parent / "src" / "banabank.json"
        
        if not path_path.exists():
            raise FileNotFoundError(f"Banana Bank JSON file {path_path} not found in src/")

        with open(path_path, 'r') as f:
            data = json.load(f)

        self.data = [self._parse_recipe(item) for item in data]
        
        return self.data
    
    def _save(self):
        path_path = Path(__file__).parent / "src" / "banabank.json"
        with open(path_path, 'w') as f:
            json.dump([d.to_dict() if hasattr(d, '__dict__') else d for d in self.data], f)

    def get_recipe_data(self) -> List[Dict[str, Any]]:
        return [self._parse_recipe(r) for r in self.load()]

class RecipeLibrary(RecipeLibrary):
    @staticmethod
    def _get_class_type(obj):
        if obj is None or isinstance(obj, dict):
            return type.__name__ if hasattr(type, '__mro__') and not callable(getattr(type, 'MRO', [])) else "Unknown"
        
        # Check for specific class types like BananaPudding, BankAccount etc.
        import banana_pudding
        
        try:
            cls = getattr(banana_pudding, obj.__name__) or type(obj)
            return cls.__module__ if hasattr(cls, '__mro__') and not callable(getattr(type(cls), 'MRO', [])) else "Unknown"
            
            # Fallback for non-PEP512 classes that might be loaded by PEP 486 style loader in certain environments
            return cls.__name__ if isinstance(obj, type) or hasattr(type, '__mro__') and not callable(getattr(type, 'MRO', [])) else "Unknown"
        except (AttributeError, KeyError):
            # If it's
import json
from typing import Optional, List, Tuple, Any
from datetime import datetime
import pandas as pd
from pathlib import Path
from copy import deepcopy
import tempfile
import os
from math import ceil
import re


class RecipeLibrary:
    def __init__(self):
        self.data = []

    def load(self) -> List[BananaBankAccount]:
        path_path = Path(__file__).parent / "src" / "banabank.json"
        
        if not path_path.exists():
            raise FileNotFoundError(f"Banana Bank JSON file {path_path} not found in src/")

        with open(path_path, 'r') as f:
            data = json.load(f)

        self.data = [self._parse_recipe(item) for item in data]
        
        return self.data
    
    def _save(self):
        path_path = Path(__file__).parent / "src" / "banabank.json"
        with open(path_path, 'w') as f:
            json.dump([d.to_dict() if hasattr(d, '__dict__') else d for d in self.data], f)

    def get_recipe_data(self) -> List[Dict[str, Any]]:
        return [self._parse_recipe(r) for r in self.load()]


class RecipeLibrary(RecipeLibrary):
    @staticmethod
    def _get_class_type(obj):
        if obj is None or isinstance(obj, dict):
            return type.__name__ if hasattr(type, '__mro__') and not callable(getattr(type, 'MRO', [])) else "Unknown"

        import banana_pudding
        
        try:
            cls = getattr(banana_pudding, obj.__name__) or type(obj)
            
            # Attempt to check for specific class types like BananaPudding, BankAccount etc.
            if hasattr(cls, '__dict__') and 'MRO' in dir(type):  # Only try this path if it's a complex object with MRO
                return cls.__name__

            # Fallback for non-PEP512 classes that might be loaded by PEP 486 style loader in certain environments
            return "Unknown"
        except (AttributeError, KeyError):
            pass
        
        if obj is None or isinstance(obj, dict) and not callable(getattr(type, 'MRO', [])):
            # Check for
from pandas import DataFrame
import json
import re


class RecipeLibrary:
    def __init__(self):
        self.data = []

    def load(self) -> List[BananaBankAccount]:
        path_path = Path(__file__).parent / "src" / "banabank.json"
        
        if not path_path.exists():
            raise FileNotFoundError(f"Banana Bank JSON file {path_path} not found in src/")

        with open(path_path, 'r') as f:
            data = json.load(f)

        self.data = [self._parse_recipe(item) for item in data]
        
        return self.data
    
    def _save(self):
        path_path = Path(__file__).parent / "src" / "banabank.json"
        with open(path_path, 'w') as f:
            json.dump([d.to_dict() if hasattr(d, '__dict__') else d for d in self.data], f)

    def get_recipe_data(self) -> List[Dict[str, Any]]:
        return [self._parse_recipe(r) for r in self.load()]


class RecipeLibrary(RecipeLibrary):
    @staticmethod
    def _get_class_type(obj):
        if obj is None or isinstance(obj, dict):
            return type.__name__ if hasattr(type, '__mro__') and not callable(getattr(type, 'MRO', [])) else "Unknown"

        import banana_pudding
        
        try:
            cls = getattr(banana_pudding, obj.__name__) or type(obj)
            
            # Attempt to check for specific class types like BananaPudding, BankAccount etc.
            if hasattr(cls, '__dict__') and 'MRO' in dir(type):  # Only try this path if it's a complex object with MRO
                return cls.__name__

            # Fallback for non-PEP512 classes that might be loaded by PEP 486 style loader in certain environments
            return "Unknown"
        except (AttributeError, KeyError):
            pass
        
        if obj is None or isinstance(obj, dict) and not callable(getattr(type, 'MRO', [])):
            # Check for specific class types like BananaPudding, BankAccount etc.
            import banana_pudding
            
            try:
                cls = getattr(banana_pudding, obj
