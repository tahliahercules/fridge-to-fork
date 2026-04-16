#------------------------------------------------------------------------------------------------------
# services/api_client.py
#
# This module is responsible for interacting with external TheMealDB API:
#  URL: https://www.themealdb.com/api.php
#
# What it does:
#  - Builds requests to TheMealDB API to search for recipes by ingredients typed by the user
#  - Calls TheMealDB API "filter.php" endpoint to get recipes with those ingredients
#  - For each recipe found, calls "lookup.php" to get full recipe details
#  - Converts the API response data into our Recipe and Ingredient objects (OOP)
#
# Final result combines:
#  - recipes from our own local MYSQL database (db.py) (LOCAL)
#  - recipes from TheMealDB API (this module) (EXTERNAL)
#------------------------------------------------------------------------------------------------------
import requests
from typing import Iterable, List

from models import Recipe, Ingredient


BASE_URL = "https://www.themealdb.com/api/json/v1/1"
#------------------------------------------------------------------------------------------------------
# get() - simple helper to call TheMealDB API with basic error handling
#------------------------------------------------------------------------------------------------------

def _get(url: str, params: dict | None = None) -> dict | None:
    """
    Simple helper to call TheMealDB API with basic error handling.
    """
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print("Error calling MealDB API:", e)
        return None

#------------------------------------------------------------------------------------------------------
# search_meals_by_ingredients ()
#
# What it does:
#  - Cleans the ingredient names provided by the user
#  - Queries TheMealDB API "filter.php" endpoint with at least one ingredient
#  - The results are limited so the app is responsive and not overloaded
#  - Gets FULL recipe details
#  - Converts the API data into our Recipe and Ingredient objects
#  - Marks these recipes as "API" source for later identification
#------------------------------------------------------------------------------------------------------
def search_meals_by_ingredients(ingredient_names: Iterable[str]) -> List[Recipe]:
    """
    Given a list of ingredient names, query TheMealDB for meals
    that use at least one of these ingredients.

    We:
    - build a comma-separated ingredient list
    - call filter.php
    - for a few results, call lookup.php to get full details
    - wrap everything into our Recipe model
    """
    names = [n.strip().lower() for n in ingredient_names if n.strip()]
    if not names:
        return []

    # Keep it simple: use first 2–3 ingredients in the API query
    limited = names[:3]
    ingredient_query = ",".join(limited)

    filter_url = f"{BASE_URL}/filter.php"
    data = _get(filter_url, params={"i": ingredient_query})

    if not data or not data.get("meals"):
        return []

    meals = data["meals"][:5]  # limit to 5 meals
    recipes: List[Recipe] = []

    for meal in meals:
        meal_id = meal.get("idMeal")
        if not meal_id:
            continue

        details = _get(f"{BASE_URL}/lookup.php", params={"i": meal_id})
        if not details or not details.get("meals"):
            continue

        full = details["meals"][0]

        title = full.get("strMeal", "Unknown meal")
        instructions = full.get("strInstructions", "No instructions available.")
        source_url = full.get("strSource") or full.get("strYoutube") or None

        # Build Ingredient list from strIngredient1..20 & strMeasure1..20
        ingredient_objs: List[Ingredient] = []
        for i in range(1, 21):
            name_key = f"strIngredient{i}"
            measure_key = f"strMeasure{i}"
            name = (full.get(name_key) or "").strip()
            measure = (full.get(measure_key) or "").strip()

            if not name:
                continue

            display_name = f"{name} ({measure})" if measure else name
            ingredient_objs.append(Ingredient(display_name))

        recipe = Recipe(
            title=title,
            ingredients=ingredient_objs,
            instructions=instructions,
            url=source_url,
            source="API",        # 👈 mark as API recipe
        )
        recipes.append(recipe)

    return recipes