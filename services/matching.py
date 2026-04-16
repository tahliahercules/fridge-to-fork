#------------------------------------------------------------------------------------------------------
# services/matching.py
# This module contains the main matching logic for finding recipes
# It:
#  - gets recipes from our own database (db.py)
#  - gets recipes from the
#  - combines them into one list avoiding duplicates
#-------------------------------------------------------------------------------------------------------
from typing import List
from models import Recipe
from db import find_recipes_by_ingredients
from services.api_client import search_meals_by_ingredients

#------------------------------------------------------------------------------------------------------
# find_recipes ()
# This is the main matching function.
# It does three things:
#  1. Gets recipes from our own database (optionally filtered by cuisine) from local MYSQL db
#  2. Gets recipes from external API (TheMealDB)
#  3. Combines them into one list avoiding simple duplicates by title
#------------------------------------------------------------------------------------------------------
def find_recipes(
    ingredient_names: List[str],
    cuisine: str | None = None
) -> List[Recipe]:
    """
    Main matching function for FridgeToFork.

    1. Get recipes from our own database (optionally filtered by cuisine)
    2. Get recipes from external API (TheMealDB)
    3. Combine them, avoiding simple duplicates by title.
    """
    db_recipes = find_recipes_by_ingredients(ingredient_names, cuisine)
    api_recipes = search_meals_by_ingredients(ingredient_names)

    existing_titles = {r.title.strip().lower() for r in db_recipes}
    combined: List[Recipe] = list(db_recipes)

    for api_recipe in api_recipes:
        if api_recipe.title.strip().lower() not in existing_titles:
            combined.append(api_recipe)

    return combined