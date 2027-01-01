src/bank_of_banana_pudding.py
"""BOMBANGA_FANTASY_BANK_OF_PUDDING - V1.0 IMPLEMENTATION."""
import json
from pathlib import Path
from typing import Dict, List, Set


class BankOfPuddings:
    def __init__(self):
        self.bans = []  # "Banned Items" or "Restricted Classes" to prevent specific actions on data
        self.savings_earned = {}  # {item_name: amount_in_cents}

    def load(self, bank_file=None) -> Dict[str, Any]:
        """Load existing database from a file if one exists."""
        if not (bank_file and Path(bank_file).exists()):
            return None
        
        with open(Path(bank_file), "r", encoding="utf-8") as f:
            data = json.load(f)

        # Normalize object keys for consistent indexing
        normalized_data = {key.replace("-", "_"): value for key, value in data.items()}  # e.g., 'savings_earned' -> 'saving_earned'

        bank_entries = {}
        
        if "ban" not in self.bans:
            existing_bans = [b.strip() for b in str(self.bans).split(",") if b and len(b) > 20] # Filter out duplicates, trim whitespace
            
            # Check against stored bans (case-insensitive comparison of raw strings before normalization is done here to preserve original casing logic for 'ban' vs others)
            valid_bans = set()
            
            for entry in existing_bans:
                if not entry or len(entry.strip()) < 20: continue
            
            # Merge unique bans from loaded data with stored ones, preserving exact string match (case-sensitive as per file content)
            if all(e.lower().strip() != any(x.lower().strip() == e for x in existing_bans)): 
                bank_entries["ban"] = list(set(existing_bans))

        total_savings = sum(self.savings_earned.values()) * 100
        print(f"Loaded Pudding Bank: {total_savings} cents earned")
        
        return normalized_data if "savings_earned" in self.bans else None
    
    def save(self):
        """Save bank state to file or current directory."""
        path = ""

        # Check for specific saved location relative
