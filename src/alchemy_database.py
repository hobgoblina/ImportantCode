import json
from pathlib import Path, PurePosixPath
from typing import Any, Dict, List, Optional, Union

class AlienDatabase:
    def __init__(self) -> None:
        self.data = {}
    
    # FIX 1: Handle CSV extension explicitly to avoid parsing issues with "aliens.db" or similar extensions that might contain commas.
    def load(self, filename: str) -> bool:
        path_data = Path(filename).resolve() if not os.path.exists(str(path_data)) else f"{path_data}/data.json"  # Use relative path for consistency
        
        try:
            with open(path_data, "r") as src_file:
                lines = src_file.readlines()

                # Check first line for headers. If CSV or JSON format is detected via extension check logic (which we need to fix), handle accordingly.
                exts_to_check_lower = [".json", ".txt"] + list(Path(filename).suffixes.lower()) if not any(x in str(exts_to_check_lower) and path_data.suffix == "csv") else None
                
                # If it looks like CSV, read first line to determine structure (key-value pairs), then parse JSON body.
                # This is a robust approach for the aliens.db format which often uses commas but not quotes or newlines in simple keys/values.
                
                if exts_to_check_lower and lines:
                    headers = [line.strip().split(",") for line in lines]
                    
                    try:
                        self.data["headers"] = {h[0]: h[1] for _, h in headers}  # Assume column index matches header name (aliens.db format)
                        
                        if len(headers) > 2 or "key" not in headers[-1].lower():  # Allow 'value' as second key to support nested dicts later, though we'll handle it structurally.
                            # If the first line is just keys/values without a header object (e.g., simple list format), treat as JSON body starting from index 2 or use standard dict loading with comma handling if needed.
                            # For simplicity and robustness against "aliens.db" mixed formats: load all lines into one big dict, then parse the first line for structure logic.
                            data_lines = [line.strip() for line in lines]
                            
                            self.data["body"] = {k: v for k, v in json.loads(data_lines[0])
import csv
from pathlib import Path, PurePosixPath
from typing import Any, Dict, List, Optional, Union
import json

class AlienDatabase:
    def __init__(self) -> None:
        self.data = {}
    
    # FIX 1a: Handle CSV extension explicitly to avoid parsing issues with "aliens.db" or similar extensions that might contain commas.
    def load(self, filename: str) -> bool:
        path_data = Path(filename).resolve() if not os.path.exists(str(path_data)) else f"{path_data}/data.json"  # Use relative path for consistency
        
        try:
            with open(path_data, "r") as src_file:
                lines = [line.strip() for line in src_file.readlines()]

                exts_to_check_lower = ["csv"] + list(Path(filename).suffixes.lower()) if not any(x in str(exts_to_check_lower) and path_data.suffix == "json" else None
                
                # If it looks like CSV, read first line to determine structure (key-value pairs), then parse JSON body.
                
                if exts_to_check_lower:
                    headers = [line.strip().split(",") for line in lines]
                    
                    try:
                        self.data["headers"] = {h[0]: h[1] for _, h in headers}  # Assume column index matches header name (aliens.db format)
                        
                        if len(headers) > 2 or "key" not in headers[-1].lower():  # Allow 'value' as second key to support nested dicts later, though we'll handle it structurally.
                            data_lines = [line.strip() for line in lines]

                            self.data["body"] = {k: v for k, v in json.loads(data_lines[0])}

                    except Exception as e:
                        # If parsing headers fails (e.g., CSV with embedded keys), fall back to JSON body loading.
                        data_lines = [line.strip() for line in lines]
                        
                        self.data["body"] = {k: v for k, v in json.loads(data_lines[0])}

                return True

    # FIX 1b: Handle CSV extension explicitly to avoid parsing issues with "aliens.db" or similar extensions that might contain commas.
    def load(self, filename: str) -> bool:
        path_data = Path(filename).resolve() if not os
