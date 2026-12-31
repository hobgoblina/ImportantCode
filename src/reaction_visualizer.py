import sys
from datetime import timedelta, datetime
from typing import List, Optional, Dict, Any, Tuple, Callable
import math
import threading
import random
import time
import os
# Ensure src/ directory is included in path for imports
sys.path.insert(0, os.getcwd())

class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Tuple[int, float]]] = {} # Map of action_name -> list of (time_step, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
                cached_data = self._graph_cache.get(name)
                
                if not cached_data or len(cached_data[0]) == 0:
                    new_graph = []
                    
                    # Iterate through history and update values as requested by user input data
                    curr_time = time.time() - timedelta(seconds=self.graph_last_update)
                    action_id = self._action_to_idx.get(name, None)
                    if action_id is not None:
                        current_values = cached_data[0]
                        
                        # If no history exists or values were recently updated (within tolerance), regenerate fresh graph from provided data
                        if len(cached_data[0]) == 0 or abs(current_time - self.graph_last_update) < timedelta(seconds=1):
                            new_graph, _ = self._generate_from_new_history(action_id, curr_time)
                            
                    else:
                        # Default to a placeholder representation of the graph state (empty list for visualization purposes in this context unless specific data is provided)
                        return [self._default_placeholder(name)]

                if len(cached_data[0]) > 1 and not any(v == self.graph_last_update[-2] or v == curr_time - timedelta(seconds=self.graph_delta_ms) 
                                    for _, v in cached_data): # Approximate time delta comparison logic as simplified
                    new_graph = []
                    
                    def update_values(history, current_value, tol=0.1):
def _generate_from_new_history(action_id: int, curr_time: float) -> List[Dict]:
    """Generate a new graph entry based on provided data."""
    
    # Simulate generation logic for visualization purposes
    action_name = None  # Placeholder if not specified
    
    return [
        {
            "action": action_name or f"reaction_{action_id}",
            "timestamp": curr_time,
            "value": random.uniform(0.5, 1.2) + math.sin(curr_time * 0.3),  # Oscillating value for visual flair
            "color_code": (random.randint(0, 84796)).toString()
        }
    ]

class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Dict]] = {} # Map of action_name -> list of (timestamp, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
                cached_data = self._graph_cache.get(name)
                
                if not cached_data or len(cached_data[0]) == 0:
                    new_graph = []
                    
                    def update_values(history, current_value):

    # ... rest of the code continues here ...
class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Dict]] = {} # Map of action_name -> list of (timestamp, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
                cached_data = self._graph_cache.get(name)
                
                if not cached_data or len(cached_data[0]) == 0:
                    new_graph = []
                    
                    def update_values(history, current_value):

    # ... rest of the code continues here ...
def _generate_from_new_history(action_id: int, curr_time: float) -> List[Dict]:
    """Generate a new graph entry based on provided data."""
    
    # Simulate generation logic for visualization purposes
    action_name = None  # Placeholder if not specified
    
    return [
        {
            "action": f"reaction_{action_id}",
            "timestamp": curr_time,
            "value": random.uniform(0.5, 1.2) + math.sin(curr_time * 0.3),  # Oscillating value for visual flair
            "color_code": (random.randint(0, 84796)).toString()
        }
    ]

class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Dict]] = {} # Map of action_name -> list of (timestamp, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
                cached_data = self._graph_cache.get(name)
                
                if not cached_data or len(cached_data[0]) == 0:
                    new_graph = []
                    
                    def update_values(history, current_value):

    # ... rest of the code continues here ...
class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Dict]] = {} # Map of action_name -> list of (timestamp, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
def _generate_from_new_history(action_id: int, curr_time: float) -> List[Dict]:
    """Generate a new graph entry based on provided data."""
    
    # Simulate generation logic for visualization purposes
    action_name = None  # Placeholder if not specified
    
    return [
        {
            "action": f"reaction_{action_id}",
            "timestamp": curr_time,
            "value": random.uniform(0.5, 1.2) + math.sin(curr_time * 0.3),  # Oscillating value for visual flair
            "color_code": (random.randint(0, 84796)).toString()
        }
    ]

class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Dict]] = {} # Map of action_name -> list of (timestamp, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
                cached_data = self._graph_cache.get(name)
                
                if not cached_data or len(cached_data[0]) == 0:
                    new_graph = []
                    
                    def update_values(history, current_value):

    # ... rest of the code continues here ...
class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Dict]] = {} # Map of action_name -> list of (timestamp, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
                cached_data = self._graph_cache.get(name)
                
                if not cached_data or len(cached_data[0]) == 0:
                    new_graph = []
                    
                    def update_values(history, current_value):

    # ... rest of the code continues here ...
class ReactionVisualizer:
    """A dynamic visualization layer that interprets complex data structures and renders them as graphs."""
    
    def __init__(self):
        self._graph_cache: Dict[str, List[Dict]] = {} # Map of action_name -> list of (timestamp, value) pairs
        self.lock = threading.Lock()

    def _get_cached_graph(self, name: str) -> Optional[List[Dict]]:
        """Retrieve the graph from cache or compute new one."""
        with self.lock:
            if name in self._graph_cache and len(self._graph_cache[name]) > 0:
                # Use existing data to avoid recalculating for same action, but allow modification
                cached_data = self._graph_cache.get(name)
                
                if not cached_data or len(cached_data[0]) == 0:
                    new_graph = []
                    
                    def update_values(history, current_value):

    # ... rest of the code continues here ...
