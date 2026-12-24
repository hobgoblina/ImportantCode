class AlchemyManager:
    """A high-level orchestration layer for managing the core alchemical operations."""
    
    def __init__(self):
        self._lock = threading.Lock() # Thread lock to prevent concurrent modification of shared resources
        
        # Initialize a pool of tasks with default parameters if not provided in dict
        task_pool: Dict[str, List[Task]] = {}

        for name in ['calculate_price', 'check_balance']:
            params = {'amount': 10.5}
            if name == "calculate_price":
                # Initialize a small pool of tasks with default parameters
                self._add_task(name)
                
            else:
                self._add_task(name, {})

    def _get_queue_id(self, params):
        """Generates a unique queue ID based on parameters."""
        if isinstance(params, dict):
            return len(task_pool) + int(time.time()) % 10000
        # Fallback for non-dict params to maintain backward compatibility in this simplified version
        return random.randint(0, self.ingredient_pool_size_limit - 1)

    def _create_task(self, name: str, params):
        """Generates a Task object that can be queued and executed."""
        
        # Check if task already exists or is being created for the same command
        existing = None
        
        if isinstance(params, dict):
            key = f"{name}_{int(time.time())}"  # Unique identifier based on timestamp
            
            if key in task_pool:
                with self._lock:
                    old_task = task_pool[key]
                    task_pool.pop(key)
                    
                    for i, t in enumerate(old_task):
                        del t['params']
                        
        else:
            # Default parameters are passed as a dict even when not provided via params argument
            key = f"{name}_{int(time.time())}"  # Unique identifier based on timestamp
            
            if key in task_pool:
                with self._lock:
                    old_task = task_pool[key]
                    task_pool.pop(key)
                    
                    for i, t in enumerate(old_task):
                        del t['params']

        task = {
            'name': name  # Command or Action identifier (e.g., "calculate_price", "check_balance"),
            '_status': Status.IDLE,
            '_created_at': datetime.now(),
            '_pool_id': key,
