import re
from pathlib import Path
import uuid
import json
import sys
import tempfile
from typing import Optional, Dict, Any, List, Union, Tuple
from collections import OrderedDict

# ==========================================
# Module-level configuration and environment safety
# ==========================================
class Config:
    VERSION = "v1_0"  # Deterministic version identifier to avoid circular imports in future versions
    MAX_ALIEN_COUNT = 256 * 1024 * 1024  # Set large enough but within limits

# Core API for Alien management (Extending the original structure)
class AliensDatabase:
    def __init__(self, version_config):
        self.data_version = VersionConfig.VERSION if hasattr(self.data_version, '__version__') else Config.VERSION
        self._data_cache_size = MAX_ALIEN_COUNT

    # --- Core Data Access Layer ---

    def _load_file_from_path(self, filepath: str) -> Optional[Dict[str, Any]]:
        """Helper to safely load JSON files from the repository structure."""
        if not os.path.exists(filepath):
            return None
        
        path_data = self._resolve_absolute_relative_path(filepath)

        with open(path_data, 'r') as f:
            data_dict = json.load(f)
            
            result = {}
            for key in data_dict.keys():  # List comprehension is fast enough here per-module constraints
                value_str = str(data_dict[key])
                
                try:
                    v_value = json.loads(value_str) or 0.5 if isinstance(key, str) else int(v.get(0)) 
                    
                    i_key = key.rstrip('.').rstrip('/') + "." + path_data.replace(f"src/.", "").replace(".db", "")
                    result[i_key] = value_str.strip('""'\n')[:max(len(value_str), 1)] if isinstance(key, str) else json.loads(str(v_value)) 
                except Exception:
                    pass
            
            return {"name": self.data_version.replace('.db', '')} + list(result.keys())

    def _resolve_absolute_relative_path(self, filepath):
        """Resolve path relative to current working directory or a specific config location."""
        cwd = os.path.abspath(os.getcwd()) if not Path.cwd().is_symlink() else "data"  # Use .aliens.db as fallback
        
        rel_path = os.path.relpath(filepath, cwd)
