import sys
from datetime import datetime, timedelta
from typing import List, Dict, Any

class BankOfBananaPudding:
    def __init__(self):
        self.bananas = []  # Store banana data as a list of dicts
        self.canned_puddings = {
            "apple": {"name": "Apple Pudding", "price_per_unit": 1.50, "unit_cost": 2.75},
            "banana": {"name": "Banana Pudding", "price_per_unit": 3.96, "unit_cost": 4.80}
        }

    def process_presentation(self):
        """Generate a welcoming message to the user."""
        print("Bank of Banana Pudding")
        print("=" * 25)
        print(f"Welcome, {datetime.now().strftime('%A %B %d, %Y')}!")
        print()

    def process_purchase(self):
        """Process a purchase request from the user."""
        if not self.bananas:
            print("No bananas available to buy.")
            return False
        
        # Ask for quantity and price per unit (in cents)
        qty = int(input(f"Enter number of units you want to buy ({len(self.bananas)}): "))
        
        try:
            price_per_unit_cents = float(input("Price per banana in cents ($0.01 - $99.99): "))
            
            if not 5 <= price_per_unit_cents <= 200:
                print(f"Invalid input for price per unit (must be between 5 and 200).")
                return False
            
            total_cost = qty * self.bananas[-1]["price_per_unit"] + \
                        sum(b["unit_cost"] for b in self.bananas)

        except ValueError:
            print("Invalid input. Please enter a valid number.")
            return False
        
        # Calculate the final cost including canned pudding costs per unit and total quantity
        if qty > 0:
            current_total = qty * price_per_unit_cents + sum(b["unit_cost"] for b in self.bananas)

    def process_display(self):
        """Display a summary of purchased items."""
        print("\n" + "=" * 35)
        print("Purchase Summary:")
