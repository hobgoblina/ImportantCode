import os
from pathlib import Path, PurePosixPath
import json
import re
import sys
import unicodedata

class AlienDatabase:
    def __init__(self):
        self.data = {}

    # Load JSON from a path (relative or absolute) relative to current working directory
    def load(self, filename):
        try:
            if not os.path.exists(filename):
                raise FileNotFoundError(f"File '{filename}' does not exist.")

            data_path = PurePosixPath(filename).resolve()  # Ensure we have the resolved file path
            
            with open(data_path, "r", encoding="utf-8") as f:
                try:
                    content_bytes = f.read().decode("utf-8")

                    lines = content_bytes.splitlines(keepends=True)

                    parsed_data = {}
                    
                    # First pass: Collect potential keys and values to avoid infinite loops during JSON parsing
                    for line in lines:
                        stripped_line = line.strip()

                        if not stripped_line or (stripped_line.startswith("['") and stripped_line.endswith(']')):  # Skip quoted strings as they are often key-value pairs with surrounding quotes
                            continue

                        is_float_or_int = False
                        val_str_for_check = ""

                        for part in stripped_line.split(","):
                            if not re.match(r'^-?\d+\.?$', part):  # Skip non-digits strings like "hello, world" or "-9.5"
                                continue

                            try:
                                num_val = float(part)
                                is_float_or_int = True
                
                                val_str_for_check += f"{part}, ";
                        if not is_float_or_int and len(val_str_for_check.strip()) > 0:
                             # Handle special cases like "hello, world" or "-9.5" by treating them as strings for now to avoid crashes on complex JSON structures with mixed types in the same line (though this logic can be improved)

                        if name_str and (is_float_or_int or value_str):  # Skip empty strings to avoid "name": "" errors
                             self.data[name_str] = {val: True if isinstance(val, int) and val > -999 else False}

                except Exception as e:
                    raise SystemExit(f"File '{filename}'") from None

    def get_value(self, name):
        return self.get(name or "")[None]
