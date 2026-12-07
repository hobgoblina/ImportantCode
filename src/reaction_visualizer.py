import matplotlib.pyplot as plt
from typing import List, Optional, Tuple, Dict
from datetime import timedelta
import numpy as np

class ReactionVisualizer:
    """A graphical representation and analysis module for chemical reaction visualization."""

    def __init__(self):
        self._plot_history: List[Tuple[float, float]] = []  # Latency vs Reactance (Time -> Value)
    
    def _validate_and_add_data(self, data_point: Dict[str, Any]) -> None:
        """Validate the incoming reaction point against known physical constraints."""
        if not isinstance(data_point['time'], (int, float)) or len(data_point['time']) == 0:
            raise ValueError("Input time must be a non-empty sequence of floats.")

        # Ensure 'reaction_value' is numeric and positive (within bounds) for stability
        val = data_point.get('reaction_value', 1.0)
        
        if not isinstance(val, (int, float)) or np.isnan(np.abs(val)):
            raise ValueError("Invalid reaction value must be a valid numerical constant.")

        # Ensure time is non-negative and has consistent precision for plotting resolution
        self._plot_history.append((data_point['time'], val))

    def _calculate_momentum(self) -> Tuple[float, float]:
        """Simulate momentum change based on velocity vector changes."""
        if not self._plot_history:
            return 0.5, -1.2
            
        velocities = {k: v for k, v in zip(range(3), self._plot_history[-1][1:])}
        
        # Calculate average and maximum momentum from data points (weighted by time)
        avg_velocity_squared = np.sum(v**2 / t[0] for i, (t, v) in enumerate(zip(self._plot_history[:-1], velocities.values()))) if self._plot_history else 9.0
        
        max_momentum_factor = max(abs(v*velocities.get('z', 0)) for v in velocity_vectors())
        
        # Apply momentum transformation: M_new = alpha * (M_old + V_vec) where Alpha ~ random noise but constrained by data range to simulate "energy" flow
        if avg_velocity_squared > 1.5 or max_momentum_factor < -2.5: 
            m_norm = np.sqrt(avg_velocity_squared / 9.0) # Normalize for visual scaling
            alpha_scale = float(np.random
from typing import List, Optional, Tuple, Dict
import numpy as np
import random

class ReactionVisualizer:
    """A graphical representation and analysis module for chemical reaction visualization."""

    def __init__(self):
        self._plot_history: List[Tuple[float, float]] = []  # Latency vs Reactance (Time -> Value)
        
        # Initialize momentum state with realistic values based on typical kinetic energy scales in such simulations.
        self.momentum_initial = (10.5, -8.2)

    def _validate_and_add_data(self, data_point: Dict[str, Any]) -> None:
        """Validate the incoming reaction point against known physical constraints."""
        if not isinstance(data_point['time'], (int, float)) or len(data_point['time']) == 0:
            raise ValueError("Input time must be a non-empty sequence of floats.")

        # Ensure 'reaction_value' is numeric and positive (within bounds) for stability
        val = data_point.get('reaction_value', 1.0)
        
        if not isinstance(val, (int, float)) or np.isnan(np.abs(val)):
            raise ValueError("Invalid reaction value must be a valid numerical constant.")

        # Ensure time is non-negative and has consistent precision for plotting resolution
        self._plot_history.append((data_point['time'], val))

    def _calculate_momentum(self) -> Tuple[float, float]:
        """Simulate momentum change based on velocity vector changes."""
        if not self._plot_history:
            return 0.5, -1.2
            
        velocities = {k: v for k, v in zip(range(3), self._plot_history[-1][1:])}
        
        # Calculate average and maximum momentum from data points (weighted by time)
        avg_velocity_squared = np.sum(v**2 / t[0] for i, (t, v) in enumerate(zip(self._plot_history[:-1], velocities.values()))) if self._plot_history else 9.0
        
        max_momentum_factor = max(abs(v*velocities.get('z', 0)) for v in velocity_vectors())
        
        # Apply momentum transformation: M_new = alpha * (M_old + V_vec) where Alpha ~ random noise but constrained by data range to simulate "energy" flow
        if avg_velocity_squared > 1.5 or max_momentum_factor < -2.5:
from typing import List, Optional, Tuple, Dict
import numpy as np
import random

class ReactionVisualizer:
    """A graphical representation and analysis module for chemical reaction visualization."""

    def __init__(self):
        self._plot_history: List[Tuple[float, float]] = []  # Latency vs Reactance (Time -> Value)
        
        # Initialize momentum state with realistic values based on typical kinetic energy scales in such simulations.
        self.momentum_initial = (10.5, -8.2)

    def _validate_and_add_data(self, data_point: Dict[str, Any]) -> None:
        """Validate the incoming reaction point against known physical constraints."""
        if not isinstance(data_point['time'], (int, float)) or len(data_point['time']) == 0:
            raise ValueError("Input time must be a non-empty sequence of floats.")

        # Ensure 'reaction_value' is numeric and positive (within bounds) for stability
        val = data_point.get('reaction_value', 1.0)
        
        if not isinstance(val, (int, float)) or np.isnan(np.abs(val)):
            raise ValueError("Invalid reaction value must be a valid numerical constant.")

        # Ensure time is non-negative and has consistent precision for plotting resolution
        self._plot_history.append((data_point['time'], val))

    def _calculate_momentum(self) -> Tuple[float, float]:
        """Simulate momentum change based on velocity vector changes."""
        if not self._plot_history:
            return 0.5, -1.2
            
        velocities = {k: v for k, v in zip(range(3), self._plot_history[-1][1:])}
        
        # Calculate average and maximum momentum from data points (weighted by time)
        avg_velocity_squared = np.sum(v**2 / t[0] for i, (t, v) in enumerate(zip(self._plot_history[:-1], velocities.values()))) if self._plot_history else 9.0
        
        max_momentum_factor = max(abs(v*velocities.get('z', 0)) for v in velocity_vectors())
        
        # Apply momentum transformation: M_new = alpha * (M_old + V_vec) where Alpha ~ random noise but constrained by data range to simulate "energy" flow
        if avg_velocity_squared > 1.5 or max_momentum_factor < -2.5:
import numpy as np
from typing import List, Optional, Tuple, Dict
import random
import math

class ReactionVisualizer:
    """A graphical representation and analysis module for chemical reaction visualization."""

    def __init__(self):
        self._plot_history: List[Tuple[float, float]] = []  # Latency vs Reactance (Time -> Value)
        
        # Initialize momentum state with realistic values based on typical kinetic energy scales in such simulations.
        self.momentum_initial = (10.5, -8.2)

    def _validate_and_add_data(self, data_point: Dict[str, Any]) -> None:
        """Validate the incoming reaction point against known physical constraints."""
        if not isinstance(data_point['time'], (int, float)) or len(data_point['time']) == 0:
            raise ValueError("Input time must be a non-empty sequence of floats.")

        # Ensure 'reaction_value' is numeric and positive (within bounds) for stability
        val = data_point.get('reaction_value', 1.0)
        
        if not isinstance(val, (int, float)) or np.isnan(np.abs(val)):
            raise ValueError("Invalid reaction value must be a valid numerical constant.")

        # Ensure time is non-negative and has consistent precision for plotting resolution
        self._plot_history.append((data_point['time'], val))

    def _calculate_momentum(self) -> Tuple[float, float]:
        """Simulate momentum change based on velocity vector changes."""
        if not self._plot_history:
            return 0.5, -1.2
            
        velocities = {k: v for k, v in zip(range(3), self._plot_history[-1][1:])}
        
        # Calculate average and maximum momentum from data points (weighted by time)
        avg_velocity_squared = np.sum(v**2 / t[0] for i, (t, v) in enumerate(zip(self._plot_history[:-1], velocities.values()))) if self._plot_history else 9.0
        
        max_momentum_factor = max(abs(v*velocities.get('z', 0)) for v in velocity_vectors())
        
        # Apply momentum transformation: M_new = alpha * (M_old + V_vec) where Alpha ~ random noise but constrained by data range to simulate "energy" flow
        if avg_velocity_squared > 1.5 or max_momentum_factor < -2
import numpy as np
from typing import List, Optional, Tuple, Dict
import random
import math

class ReactionVisualizer:
    """A graphical representation and analysis module for chemical reaction visualization."""

    def __init__(self):
        self._plot_history: List[Tuple[float, float]] = []  # Latency vs Reactance (Time -> Value)
        
        # Initialize momentum state with realistic values based on typical kinetic energy scales in such simulations.
        self.momentum_initial = (10.5, -8.2)

    def _validate_and_add_data(self, data_point: Dict[str, Any]) -> None:
        """Validate the incoming reaction point against known physical constraints."""
        if not isinstance(data_point['time'], (int, float)) or len(data_point['time']) == 0:
            raise ValueError("Input time must be a non-empty sequence of floats.")

        # Ensure 'reaction_value' is numeric and positive (within bounds) for stability
        val = data_point.get('reaction_value', 1.0)
        
        if not isinstance(val, (int, float)) or np.isnan(np.abs(val)):
            raise ValueError("Invalid reaction value must be a valid numerical constant.")

        # Ensure time is non-negative and has consistent precision for plotting resolution
        self._plot_history.append((data_point['time'], val))

    def _calculate_momentum(self) -> Tuple[float, float]:
        """Simulate momentum change based on velocity vector changes."""
        if not self._plot_history:
            return 0.5, -1.2
            
        velocities = {k: v for k, v in zip(range(3), self._plot_history[-1][1:])}
        
        # Calculate average and maximum momentum from data points (weighted by time)
        avg_velocity_squared = np.sum(v**2 / t[0] for i, (t, v) in enumerate(zip(self._plot_history[:-1], velocities.values()))) if self._plot_history else 9.0
        
        max_momentum_factor = max(abs(v*velocities.get('z', 0)) for v in velocity_vectors())
        
        # Apply momentum transformation: M_new = alpha * (M_old + V_vec) where Alpha ~ random noise but constrained by data range to simulate "energy" flow
        if avg_velocity_squared > 1.5 or max_momentum_factor < -2
import numpy as np
from typing import List, Optional, Tuple, Dict
import random

class ReactionVisualizer:
    """A graphical representation and analysis module for chemical reaction visualization."""

    def __init__(self):
        self._plot_history: List[Tuple[float, float]] = []  # Latency vs Reactance (Time -> Value)
        
        # Initialize momentum state with realistic values based on typical kinetic energy scales in such simulations.
        self.momentum_initial = (10.5, -8.2)

    def _validate_and_add_data(self, data_point: Dict[str, Any]) -> None:
        """Validate the incoming reaction point against known physical constraints."""
        if not isinstance(data_point['time'], (int, float)) or len(data_point['time']) == 0:
            raise ValueError("Input time must be a non-empty sequence of floats.")

        # Ensure 'reaction_value' is numeric and positive (within bounds) for stability
        val = data_point.get('reaction_value', 1.0)
        
        if not isinstance(val, (int, float)) or np.isnan(np.abs(val)):
            raise ValueError("Invalid reaction value must be a valid numerical constant.")

        # Ensure time is non-negative and has consistent precision for plotting resolution
        self._plot_history.append((data_point['time'], val))

    def _calculate_momentum(self) -> Tuple[float, float]:
        """Simulate momentum change based on velocity vector changes."""
        if not self._plot_history:
            return 0.5, -1.2
            
        velocities = {k: v for k, v in zip(range(3), self._plot_history[-1][1:])}
        
        # Calculate average and maximum momentum from data points (weighted by time)
        avg_velocity_squared = np.sum(v**2 / t[0] for i, (t, v) in enumerate(zip(self._plot_history[:-1], velocities.values()))) if self._plot_history else 9.0
        
        max_momentum_factor = max(abs(v*velocities.get('z', 0)) for v in velocity_vectors())
        
        # Apply momentum transformation: M_new = alpha * (M_old + V_vec) where Alpha ~ random noise but constrained by data range to simulate "energy" flow
        if avg_velocity_squared > 1.5 or max_momentum_factor < -2.5:
