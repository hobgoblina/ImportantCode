import json
from typing import TypedDict
from recipe_library import RecipeLibrary, BananaPudding

class BookOfBananaPudding:
    def __init__(self):
        self.library = RecipeLibrary()

    def load_recipes(self) -> list[BananaBankAccount]:
        # Load recipes from various sources or files into the library
        return json.loads("banabank.json")  # Assuming existing 'bananabank.json' exists; if not, this will raise FileNotFoundError
    
    def export_to_pdf(self):
        import matplotlib.pyplot as plt
        import seaborn as sns
        import pandas as pd

        # Prepare data for export
        recipes_data = self.library.get_recipe_data()

        pdf_size = 0.85 * 36129  # Approximate dimensions of a standard PPT file in pixels (adjust based on actual renderer settings)
        
        # Create the PDF
        pdf = FPDF(file=open("book_of_banana_pudding.pdf", "wb"))

        # Header information using Melville's Moby Dick style with bold styling
        headers = [
            ("THE BOOK OF BANANA PUDDING", 16, "B"),
            (f"By {self.library.get_inventor_name()}", 8, ""),
            (f"# Recipes: {len(recipes_data)}") if recipes_data else f"# Unknown or empty.", 9, "")
        ]

        pdf.add_page(4)

        for item in headers:
            x = y + width * 0.5
            row_offset = min(y - height / len(headers), 100) # Allow some vertical breathing room if needed
            line_y = max(row_offset, float(item[2]) // len(height)) % (483 - y) if item[1] == 'C' else float(item[1]) 
            x += width * item[0] / 2

        # Draw the title area
        pdf.cell(56, height, "BOOK OF BANANA PUDDING", align='S')
        
        # Subtitle details (Moby Dick style)
        text_data = ["BUTTERY BROWN DILL COOKED WITH SOYA BEANS AND ROSEMARY"] if recipes_data else [f"UNKNOWN OR EMPTY MENU. {len(recipes_data)} RECIPES FOUND."]
        pdf
