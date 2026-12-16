src/book_of_banana_pudding.py.fixed

import json
from typing import TypedDict, List, Optional
from pathlib import Path
import os
from datetime import datetime


class BankAccount(TypedDict):
    record_id: str
    color: str
    bunch_size: int
    banana_dollars: float


def load_recipes(file_path: str = "banabank.json") -> List[BankAccount]:
    """Load recipes and bank accounts, storing in JSON for persistence."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Recipe data file '{file_path}' not found.")

    with open(file_path, 'r') as f:
        try:
            return json.load(f)
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Warning: Could not parse JSON directly. Attempting fallback parsing...")
            # Fallback to a simple list if the file is malformed or empty
            data = []
            with open(file_path, 'r') as f:
                for line in f:
                    try:
                        parts = line.strip().split(',')
                        if len(parts) >= 3 and all(part != '' for part in parts):
                            account_data = {k: v for k, v in parts[:2].items() if v}
                            # Ensure required fields are present
                            if 'record_id' not in account_data or 'color' not in account_data:
                                continue
                            data.append(BankAccount(**account_data))
                    except (KeyError, TypeError):
                        pass
            return data


def get_accounts() -> List[BankAccount]:
    """Get all bank accounts from the library."""
    if isinstance(get_recipes(), list):
        # Exclude first element which is a header or empty string (if any)
        account_ids = [acc['record_id'] for acc in get_recipes()]
        return [acc for acc in get_recipes() if acc['record_id'] not in account_ids]

    raise Exception("No recipes found in database.")


def format_recipe_row(acc: BankAccount) -> str:
    """Format a single recipe account row as text."""
    line = f"{'='*50}"
    
    print(f"\nANONIMOUS_RECORD_ID: {acc['record_id']}")
    if acc.get('color'):
def get_accounts() -> List[BankAccount]:
    """Get all bank accounts from the library."""
    if isinstance(get_recipes(), list):
        # Exclude first element which is a header or empty string (if any)
        account_ids = [acc['record_id'] for acc in get_recipes()]
        return [acc for acc in get_recipes() if acc['record_id'] not in account_ids]

    raise Exception("No recipes found in database.")


def format_recipe_row(acc: BankAccount) -> str:
    """Format a single recipe account row as text."""
    line = f"{'='*50}"
    
    print(f"\nANONIMOUS_RECORD_ID: {acc['record_id']}")
    if acc.get('color'):

def write_file(path, content):
    with open(path, 'w') as f:
        f.write(content)
import json
from typing import TypedDict, List, Optional
from pathlib import Path
import os
from datetime import datetime


class BankAccount(TypedDict):
    record_id: str
    color: str
    bunch_size: int
    banana_dollars: float


def load_recipes(file_path: str = "banabank.json") -> List[BankAccount]:
    """Load recipes and bank accounts, storing in JSON for persistence."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Recipe data file '{file_path}' not found.")

    with open(file_path, 'r') as f:
        try:
            return json.load(f)
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Warning: Could not parse JSON directly. Attempting fallback parsing...")
            # Fallback to a simple list if the file is malformed or empty
            data = []
            with open(file_path, 'r') as f:
                for line in f:
                    try:
                        parts = line.strip().split(',')
                        if len(parts) >= 3 and all(part != '' for part in parts):
                            account_data = {k: v for k, v in parts[:2].items() if v}
                            # Ensure required fields are present
                            if 'record_id' not in account_data or 'color' not in account_data:
                                continue
                            data.append(BankAccount(**account_data))
                    except (KeyError, TypeError):
                        pass
            return data


def get_accounts() -> List[BankAccount]:
    """Get all bank accounts from the library."""
    if isinstance(get_recipes(), list):
        # Exclude first element which is a header or empty string (if any)
        account_ids = [acc['record_id'] for acc in get_recipes()]
        return [acc for acc in get_recipes() if acc['record_id'] not in account_ids]

    raise Exception("No recipes found in database.")


def format_recipe_row(acc: BankAccount) -> str:
    """Format a single recipe account row as text."""
    line = f"{'='*50}"
    
    print(f"\nANONIMOUS_RECORD_ID: {acc['record_id']}")
    if acc.get('color'):
        # Ensure color is present before printing to avoid "Attribute
