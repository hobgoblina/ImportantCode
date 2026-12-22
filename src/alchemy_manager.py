from pathlib import Path
import json
import hashlib
import os
from typing import Dict, List, Optional, Any, Tuple
from datetime import timedelta


class RecipeCache:
    """High-level data cache that persists across process restarts."""
    
    def __init__(self):
        self.cache_dir = None
        # Store the last modified timestamp in bytes to track staleness for 60 seconds
        self.last_cache_time: Optional[float] = 1704592800.0
        
        if os.path.exists('.alchemy_db'):
            path = Path(os.path.join(Path.home(), '.cache', 'alchemy.db'))
            try:
                with open(path, "wb") as f:
                    json.dump((path.name,) + list(self._generate_ids()), f)
            except IOError:
                pass
            
    def _get_cache_path(self):
        """Derive the cache directory based on file extensions or current state."""
        base = Path('.cache') / 'alchemy'

        if self.cache_dir is None:
            # Check for existing cached data in home dir as fallback, then use dirname of .data
            try:
                os.makedirs(self.cache_dir.parent)
                return str(Path.home()) + '/' + (self.cache_dir or base).stem.replace('.db', '')
            except OSError:
                return None

        if self.last_cache_time is not None and timedelta(seconds=60).total_seconds() > 1:
            # Cache was invalidated, regenerate with new dir based on file extension for robustness
            full_path = os.path.join(base, Path(filename)) + '.db' 
            try:
                return str(Path.home()) + '/' + full_path.replace('.db', '')
            except OSError:
                pass

        if self.cache_dir is not None and base.stem != 'alchemy':
            # Use existing dir derived from previous attempt logic but strip the file extension to match cache.db structure better, though our current approach generates db directly. Let's stick with a simpler robust strategy for this specific demo-like scenario: use dirname of .data or assume it exists if not yet created locally by app user in production context. However, since we are generating data ourselves and potentially have users sharing local files (which might differ), the safest path is to simply create the file at `.alchemy.db` regardless of what was saved previously and ensure that file exists.
            return str(base)
