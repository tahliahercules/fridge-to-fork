# --------------------------------------------------------------------------------------------------------
# models.py
# This modules defines our main data classes (OOP models) for Ingredients and Recipes
#  - Ingredient class: one ingredient (e.g.,"cheese")
#  - Recipe class: one recipe (e.g., title, ingredients, instruction, etc.
# --------------------------------------------------------------------------------
from typing import List

#-------------------------------------------------------------------------------
# Ingredient class
# This class represents a single ingredient entered by the user
# from the database/API
# keeping it clean and lowercase for easier matching and consistency
#---------------------------------------------------------------------------------
class Ingredient:
    """
    Represents a single ingredient.
    Example: 'eggs', 'milk'
    """

    def __init__(self, name: str):
        # Store the ingredient name in a clean and consistent way
        self.name = name.strip().lower()

    def __repr__(self) -> str:
        return f"Ingredient(name='{self.name}')"

#-------------------------------------------------------------------------------
# Recipe class
# This class represents a single recipe
# A recipe has:
#  - title: name of the recipe
#  - ingredients: list of Ingredient objects or strings
#  - instructions: instructions on how to cook the recipe
#  - url: optional URL link to a full recipe
#  - source: indicates if the recipe is from our LOCAL database or external API
#-------------------------------------------------------------------------------

class Recipe:
    """
    Represents a recipe with a title, list of ingredients and instructions.
    Includes optional URL and source (LOCAL or API).
    """

    def __init__(
        self,
        title: str,
        ingredients: List,
        instructions: str,
        url: str | None = None,
        source: str = "LOCAL"   # LOCAL by default
    ):
        # Recipe name
        self.title = title.strip()
        # List of Ingredient objects OR plain strings
        self.ingredients = ingredients
        # Text description of how to cook it
        self.instructions = instructions
        # Optional source URL (e.g. from an API or website)
        self.url = url
        # LOCAL or API
        self.source = source

    def ingredient_names(self) -> list[str]:
        """
        Return a list of ingredient names as simple strings.
        Used for matching and displaying.
        """
        names = []
        for item in self.ingredients:
            if isinstance(item, Ingredient):
                names.append(item.name)
            else:
                names.append(str(item).strip().lower())
        return names

    def to_dict(self) -> dict:
        """
        Convert the recipe into a simple dictionary.
        Easy to send to templates or JSON.
        """
        return {
            "title": self.title,
            "ingredients": self.ingredient_names(),
            "instructions": self.instructions,
            "url": self.url,
            "source": self.source,   # 👈 key for badges
        }

    def __repr__(self) -> str:
        # Controls how the recipe shows up when we print it
        return f"Recipe(title='{self.title}', ingredients={self.ingredient_names()}, source='{self.source}')"