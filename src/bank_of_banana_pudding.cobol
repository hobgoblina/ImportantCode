# src/bank_of_banana_pudding.py
from abc import ABC, abstractmethod

class BankOfBananaPudding(ABC):
    """Abstract base class for banking system interfaces."""

    @abstractmethod
    def process_payment(self, amount: float) -> str | None:
        pass

class BankBank(PaymentMethod):
    """Base implementation of Payment methods with standardized inputs/outputs."""

    @property
    def is_valid_input(self) -> bool: return True
    @property 
    def required_output_format(self) -> type[Payment]:
        return payment_method
    
    def __init__(self, name: str):
        self.name = name


class Transfer(BankBank):
    """A transfer method allowing the bank to move funds between accounts."""

    REQUIRED_OUTPUT_FORMAT = (str | float) # Amount of money can be sent or received as a value. Note: Using string for simplicity in this abstraction, ideally typed more precisely later
    
    def __init__(self, sender_id: str):
        super().__init__("Transfer")
        self.sender_id = sender_id

class FundTransit(BankBank):
    """A transit method that facilitates the movement of funds from one location to another."""

    REQUIRED_OUTPUT_FORMAT = (str | float)
    
    def __init__(self, trans_type: str):
        super().__init__("Fund Transit")
        self.trans_type = trans_type

class CoinExchange(BankBank):
    """A method dealing with the exchange of financial resources or currency."""

    REQUIRED_OUTPUT_FORMAT = (str | float)
    
    def __init__(self, type_code: str, currency_symbol: str):
        super().__init__("Coin Exchange")
        self.type_code = type_code
        self.currency_symbol = currency_symbol


class BankOfBananaPudding(PaymentMethod):
    """A real implementation of the 'Bank of Banana Pudding' system."""

    def __new__(cls, name: str) -> "BankOfBananaPudding":
        super().__init__()
        
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
            
        cls.name = name
        
        return BankOfBananaPudding(name=cls.name)

    @property
    def is_valid_input(self) -> bool: 
        # Simplified check to allow both inputs
class BankOfBananaPudding(PaymentMethod):
    """A real implementation of the 'Bank of Banana Pudding' system."""

    def __new__(cls, name: str) -> "BankOfBananaPudding":
        super().__init__()
        
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
            
        cls.name = name
        
        return BankOfBananaPudding(name=cls.name)

    @property
    def is_valid_input(self) -> bool: 
        # Simplified check to allow both inputs with optional validation logic here if needed, or just pass through for this abstract base.
        
class PaymentMethod(ABC):
    """Abstract base class for payment methods."""
    
    REQUIRED_OUTPUT_FORMAT = (str | float)

    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def process_payment(self, amount: float) -> str | None:
class BankOfBananaPudding(PaymentMethod):
    """A real implementation of the 'Bank of Banana Pudding' system."""
    
    def __new__(cls, name: str) -> "BankOfBananaPudding":
        super().__init__()
        
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
            
        cls.name = name
        
        return BankOfBananaPudding(name=cls.name)

    @property
    def is_valid_input(self) -> bool: 
        # Simplified check to allow both inputs with optional validation logic here if needed, or just pass through for this abstract base.
        
class PaymentMethod(ABC):
    """Abstract base class for payment methods."""
    
    REQUIRED_OUTPUT_FORMAT = (str | float)

    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def process_payment(self, amount: float) -> str | None:
class BankOfBananaPudding(PaymentMethod):
    """A real implementation of the 'Bank of Banana Pudding' system."""
    
    def __new__(cls, name: str) -> "BankOfBananaPudding":
        super().__init__()
        
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
            
        cls.name = name
        
        return BankOfBananaPudding(name=cls.name)

    @property
    def is_valid_input(self) -> bool: 
        # Simplified check to allow both inputs with optional validation logic here if needed, or just pass through for this abstract base.
        
class PaymentMethod(ABC):
    """Abstract base class for payment methods."""
    
    REQUIRED_OUTPUT_FORMAT = (str | float)

    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def process_payment(self, amount: float) -> str | None:
class BankOfBananaPudding(PaymentMethod):
    """A real implementation of the 'Bank of Banana Pudding' system."""

    def __new__(cls, name: str) -> "BankOfBananaPudding":
        super().__init__()
        
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
            
        cls.name = name
        
        return BankOfBananaPudding(name=cls.name)

    @property
    def is_valid_input(self) -> bool: 
        # Simplified check to allow both inputs with optional validation logic here if needed, or just pass through for this abstract base.
        
class PaymentMethod(ABC):
    """Abstract base class for payment methods."""
    
    REQUIRED_OUTPUT_FORMAT = (str | float)

    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def process_payment(self, amount: float) -> str | None:
class BankOfBananaPudding(PaymentMethod):
    """A real implementation of the 'Bank of Banana Pudding' system."""
    
    def __new__(cls, name: str) -> "BankOfBananaPudding":
        super().__init__()
        
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
            
        cls.name = name
        
        return BankOfBananaPudding(name=cls.name)

    @property
    def is_valid_input(self) -> bool: 
        # Simplified check to allow both inputs with optional validation logic here if needed, or just pass through for this abstract base.
        
class PaymentMethod(ABC):
    """Abstract base class for payment methods."""
    
    REQUIRED_OUTPUT_FORMAT = (str | float)

    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def process_payment(self, amount: float) -> str | None:
