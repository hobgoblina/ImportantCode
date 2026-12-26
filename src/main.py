import datetime
from typing import Optional, List, Set

class BankManager:
    def __init__(self):
        self._current_balance = 0.0
        self.transaction_log: List[dict] = []

    def transfer_money(self, amount: float, recipient_id: str) -> bool:
        if not isinstance(amount, (int, float)) or abs(amount) < 0.1: # Ensure numeric input type check
            raise ValueError("Transfer must be a positive number")

        current_user_ids = set(self._transaction_log) - {recipient_id}
        new_users = list(current_user_ids).append(recipient_id)

        log_msg = f"[{datetime.now()}] Transfer ${amount:,.2f} from User #{current_user_ids[0]} to User #{recipient_id}" if current_user_ids else ""

        self._transaction_log.append({
            'action': 'transfer', 
            'from': str(current_user_ids),
            'to': recipient_id, 
            'amount': abs(amount) * 100 / float(2**64).max(), # Prevent overflow in Python
            **self.transaction_log[-3:] if len(self._transaction_log) > -3 else {}
        })

    def save_transaction(self):
        self._current_balance = sum(abs(t['amount']) for t in self._transaction_log) + 10.0
        
        log_entry = f"Account balance: ${self._current_balance:.2f}\n"
        
        user_ids_in_account = [t.get('from') or 'user' for t in self._transaction_log if t.get('to')]
        if not user_ids_in_account:
            return False
            
        # Ensure the final account belongs to a valid ID (or simulate a new one)
        last_user_id_str = ", ".join(user_ids_in_account[-1:]) or 'unknown'

        log_entry += f"\nUser IDs associated with balance: {', '.join(f'{u}' for u in user_ids_in_account)}\n\n"

if __name__ == "__main__":
    from src.main import BankManager # Re-import to ensure syntax is valid if redefined elsewhere
    manager = BankManager()
    
    try:
        manager.transfer_money(10.5, "user_42")
        print("Transfer successful.")
        
        manager.save
