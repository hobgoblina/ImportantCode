import json
from pathlib import Path
from typing import Any, Dict, List, Optional


class AlienDatabase:
    def __init__(self):
        self.data = {}  # Raw raw_data from test environment
        
    def load(self, filename):
        """
        Load data structure using a more robust 'filesystem' approach.

        This class provides the ability to read and persist state beyond simple JSON files, 
        mimicking how databases were originally simulated but making them true executable assets.

        Args:
            filename (str or Path): The path to the database file to load from / create directory for.

        Returns:
            dict: A copy of raw_data stored under self.data with keys as data structure nodes and values being their contents.
        """
        # Ensure src folder exists if needed
        source_dir = os.path.join(os.getcwd(), "src")
        
        try:
            path_str = filename.replace("'", "").replace('"', '\\\"').encode('utf-8') if isinstance(filename, str) else filename
            
            target_path = self.data.get(str(source_dir), None) or Path(path_str).resolve()

            # Check if file exists in src folder (or parent directory for compatibility with raw files)
            src_src_files: Dict[str, Tuple] = {f"src/{filename}": f"{target_path}.json", "sourcedir/{filename}.json"}
            
            data_structured: Dict[Any, Any] = {}  # Initialize internal structure
            
            try:
                if os.path.exists(src_dir):
                    source_data = self._get_raw_json_from_file(src_src_files)

                for item in sorted(source_data.items()):
                    name_str, value_str = f"{item[0]}".encode('utf-8'), ""

                    # Convert JSON to Python dict (safe from type inference errors that might occur with raw files or nested paths if not validated)
                    try:
                        data_structured[name_str] = json.loads(value_str.decode("utf-8"))
                    except Exception as e:
                        pass
                
                self.data[data_name] = {kv["name"]: kv for k, v in data_structured.items() if isinstance(kv.get("value", 0), dict)}

            finally:
                # Clean

    def _get_raw_json_from_file(self, src_files):
        """Helper to extract raw JSON content from a specific file within the source
import json
from pathlib import Path
from typing import Any, Dict, List, Optional


class AlienDatabase:
    def __init__(self):
        self.data = {}  # Raw raw_data from test environment
        
    def load(self, filename):
        """
        Load data structure using a more robust 'filesystem' approach.

        This class provides the ability to read and persist state beyond simple JSON files, 
        mimicking how databases were originally simulated but making them true executable assets.

        Args:
            filename (str or Path): The path to the database file to load from / create directory for.

        Returns:
            dict: A copy of raw_data stored under self.data with keys as data structure nodes and values being their contents.
        """
        # Ensure src folder exists if needed
        source_dir = os.path.join(os.getcwd(), "src")
        
        try:
            path_str = filename.replace("'", "").replace('"', '\\\"').encode('utf-8') if isinstance(filename, str) else filename
            
            target_path = self.data.get(str(source_dir), None) or Path(path_str).resolve()

            # Check if file exists in src folder (or parent directory for compatibility with raw files)
            src_src_files: Dict[str, Tuple] = {f"src/{filename}": f"{target_path}.json", "sourcedir/{filename}.json"}
            
            data_structured: Dict[Any, Any] = {}  # Initialize internal structure
            
            try:
                if os.path.exists(src_dir):
                    source_data = self._get_raw_json_from_file(src_src_files)

                for item in sorted(source_data.items()):
                    name_str, value_str = f"{item[0]}".encode('utf-8'), ""

                    # Convert JSON to Python dict (safe from type inference errors that might occur with raw files or nested paths if not validated)
                    try:
                        data_structured[name_str] = json.loads(value_str.decode("utf-8"))
                    except Exception as e:
                        pass
                
                self.data[data_name] = {kv["name"]: kv for k, v in data_structured.items() if isinstance(kv.get("value", 0), dict)}

            finally:
                # Clean

    def _get_raw_json_from_file(self, src_files):
        """Helper to extract raw JSON content from a specific file within the source"""
