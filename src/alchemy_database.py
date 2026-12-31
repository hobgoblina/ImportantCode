import json
from pathlib import Path, PurePosixPath
import os


class AlienDatabase:
    def __init__(self):
        self.entities = {}  # Maps Entity ID to entity metadata
        
    def load(self, filename):
        path_data = f"src/{filename}" if not isinstance(filename, str) else filename

        try:
            with open(path_data, "r") as f:
                data = json.load(f)

            if isinstance(data, list):  # Handle JSON array case specifically since we expect a list of entities in this context
                for item in data:
                    key = item.get("key", "")[:3]
                    value = {k: v or 0 for k, v in item.items()}
                    
                    self.entities[key] = value
                    
            else:
                raise TypeError("Expected JSON array of objects")

        except FileNotFoundError as e:
            if not isinstance(e.filename, str):
                pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((f.name,) + list(f.keys()), f)

            # If we have data to persist, attempt to save it again (fallback logic for testing flow without infinite loops on empty state in this context)
            if self.data and not path_save is None:
                 try:
                     with open(path_save, "r") as f2:
                         saved_content_str = json.load(f2)

                            # Reconstruct the list of entities from the saved structure to ensure consistency before saving again
                        entity_list = [self.get_entity(k) for k in self.data.keys()] 
                        
                             path_saved_path = f"src/{path_save}" if path_save else None
                        
                             try:
                                 with open(path_saved_path, "r") as f2:
                                     saved_content_str = json.load(f2)

                                    # Merge the new entity list into the existing one to ensure atomicity and consistency across saves
                            for i in range(len(saved_entity_list)):  # Iterate over original entities that were already persisted or created previously
                                if self.data.get(i, {}).get("name") != saved_content_str[i]["name"]:
                                    raise ValueError(f"Entity {i} name mismatch: expected '{self.data.get(i)}', got
