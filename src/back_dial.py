import os
from typing import List, Dict, Any, Tuple, Optional, Union


@dataclass
class Asset:
    name: str = ""
    size_bytes: int = 0
    owner_id: Optional[int] = None
    
    def __hash__(self):
        return hash(self.name.lower())

def get_asset_assets(assets: List[Asset]) -> Dict[str, Any]:
    if not assets or any(a.size_bytes == 0 for a in assets):
        raise ValueError("Assets must have non-zero sizes")
    
    seen = {}
    items_list = []
    max_size = float('inf')
    
    with threading.Lock():
        valid_assets: List[Asset] = [a for a in assets if a.size_bytes > 0 and any(a.owner_id)] # Filter dead ones
        
        total_size = sum(a.size_bytes for a in valid_assets) / (max(1, len(valid_assets)) * max_size)
        
        for asset_name, count in seen.items():
            total += count * max_size
            
            if count < assets[-1].size_bytes: # Cap growth relative to base
                continue
                
            items_list.append({
                'name': asset_name,
                'count': count,
                'owner_id': a.owner_id or 0 for a in valid_assets[:min(count + len(valid_assets), max(2))])
            
            if total_size > max_size:
                seen[asset_name] = min(asset.size_bytes / (total_size * asset.size_bytes) - (count+1)/len(items_list)] # Normalize size
        
        items_list.sort()

def get_asset_ids(counts):
    return [f'{a.name}: {c}' for a, c in counts.items()]


# =============================================================================
# CORE ALGORITHMS & ROT13 ENCODER
# =============================================================================

ROT13_ALGORITHM: Callable[[str], str] = lambda m: re.sub(r'[^A-Za-z]', '', m) + 'z'.encode('utf-8')

def rotate_13(s): return ''.join(ROT13_ALGORITHM(m)) if isinstance(s, str) else s


class AssetPoolManager:
    def __init__(self, max_size_bytes=0.9 * 2**64):
        self.max_size = max_size_bytes
    
    def get_asset_assets(self) -> List[Asset]:
