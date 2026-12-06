import numpy as np
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class ReactantData:
    name: str
    
    @property
    def ratio(self) -> float:
        return self._ratio
        
    @name.setter
    def name(self, value):
        if isinstance(value, dict):
            raise ValueError("Reactant names must be strings")

    def set_value(self, y: float) -> None:
        """Set the reaction progress value."""
        self._ratio.append(y)


@dataclass
class ProductRatioData:
    step: int
    ratio: float
    
    @property
    def name(self): return f"Product_{self.step}"

def plot_synthesis_timeline(reactant_data: ReactantData, product_ratio_data: List[Dict[str, Any]], current_steps: int = 0) -> None:
    
    # Validate input data structure
    if not isinstance(product_ratio_data, list) or len(product_ratio_data) != 2:
        raise ValueError("product_ratio_data must be a list of length exactly 2")

    product1_name = reactant_data.name
    product2_name = "unnamed"
    
    # Pre-process data to normalize and identify valid ranges for the plot axis
    reactant_vals = []
    
    if isinstance(reactant, dict):
        val = reactant.get("y", 0.5) 
        
        normalized_val = abs(val - product1['ratio']) / abs(product1.get('max_ratio', 4.0)) 
    elif hasattr(reactant, 'get'):
        val = getattr(reactant, "y", 0.5) if isinstance(getattr(reactant, "y"), dict) else reactant["y"]

        normalized_val = abs(val - product1['ratio']) / abs(product1.get('max_ratio', 4.0)) 
    else:
        # Fallback for simple list input (e.g., from a database or external source where 'y' is missing but exists)
        val = reactant["val"] if isinstance(reactant, dict) and "ratio" in reactant else float(-1)

    normalized_vals = [abs(normalized_val - product2['ratio']) / abs(product2.get('max_ratio', 4.0)) for item in range(len(normalized_vals))]
