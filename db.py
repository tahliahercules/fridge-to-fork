#--------------------------------------------------------------------------------------------------------------
# db.py
# This file interacts with the MySQL database to get recipes based on ingredients.
# It:
#  - connects to the Recipe_generator database
#  - runs a query to find recipes that match the input ingredients by the user
#  - converts the rows from SQL data into Recipe and Ingredient objects (OOP)
#--------------------------------------------------------------------------------------------------------------

import mysql.connector
from typing import Iterable, List

from models import Recipe, Ingredient
from config import DB_CONFIG   # <-- Use environment variables safely

#--------------------------------------------------------------------------------------------------------------
# SQL DATABASE CONNECTION
# This function creates and returns a connection to the MySQL database used by this project.
# It now uses DB_CONFIG from config.py, which pulls credentials from environment variables.
# This prevents exposing passwords in public repositories.
#--------------------------------------------------------------------------------------------------------------

def get_connection():
    """
    Create a connection to the MySQL database using environment variables.
    """
    return mysql.connector.connect(**DB_CONFIG)

#--------------------------------------------------------------------------------------------------------------
# find_recipes_by_ingredients()
#--------------------------------------------------------------------------------------------------------------

def find_recipes_by_ingredients(
    ingredient_names: Iterable[str],
    cuisine: str | None = None,
) -> List[Recipe]:
   
    cleaned = [name.strip().lower() for name in ingredient_names if name.strip()]
    if not cleaned:
        return []

    ingredient_placeholders = ", ".join(["%s"] * len(cleaned))

    query = f"""
        SELECT
            r.Recipe_id,
            r.Name,
            r.Cuisine,
            r.Instructions,
            r.Ingredient_summary,
            (
                SELECT GROUP_CONCAT(
                    DISTINCT i2.Name
                    ORDER BY i2.Name
                    SEPARATOR ', '
                )
                FROM RecipeIngredients ri2
                JOIN Ingredients i2 ON ri2.Ingredient_id = i2.Ingredient_id
                WHERE ri2.Recipe_id = r.Recipe_id
            ) AS ingredient_list
        FROM Recipes r
        WHERE EXISTS (
            SELECT 1
            FROM RecipeIngredients ri
            JOIN Ingredients i ON ri.Ingredient_id = i.Ingredient_id
            WHERE ri.Recipe_id = r.Recipe_id
              AND LOWER(i.Name) IN ({ingredient_placeholders})
        )
    """

    params: list = list(cleaned)

    if cuisine:
        query += " AND LOWER(r.Cuisine) = %s"
        params.append(cuisine.strip().lower())

    conn = get_connection()
    recipes: List[Recipe] = []

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params)
        rows = cursor.fetchall()

        for row in rows:
            ingredient_list_raw = row.get("ingredient_list") or ""
            ingredient_objs = [
                Ingredient(name.strip())
                for name in ingredient_list_raw.split(",")
                if name.strip()
            ]

            recipe = Recipe(
                title=row["Name"],
                ingredients=ingredient_objs,
                instructions=row["Instructions"],
                url=None,
                source="LOCAL",
            )
            recipes.append(recipe)
    finally:
        conn.close()

    return recipes

#--------------------------------------------------------------------------------------------------------------
# get_all_recipes()
#--------------------------------------------------------------------------------------------------------------

def get_all_recipes(limit: int | None = None) -> List[Recipe]:
    """
    Return all recipes from the local SQL database.
    """
    query = """
        SELECT
            r.Recipe_id,
            r.Name,
            r.Cuisine,
            r.Instructions,
            GROUP_CONCAT(DISTINCT i.Name ORDER BY i.Name SEPARATOR ', ') AS ingredient_list
        FROM Recipes r
        LEFT JOIN RecipeIngredients ri ON r.Recipe_id = ri.Recipe_id
        LEFT JOIN Ingredients i ON ri.Ingredient_id = i.Ingredient_id
        GROUP BY r.Recipe_id
        ORDER BY r.Name ASC
    """

    if limit is not None:
        query += " LIMIT %s"

    conn = get_connection()
    recipes: List[Recipe] = []

    try:
        cursor = conn.cursor(dictionary=True)
        if limit is not None:
            cursor.execute(query, (limit,))
        else:
            cursor.execute(query)

        rows = cursor.fetchall()

        for row in rows:
            ingredient_list_raw = row.get("ingredient_list") or ""
            ingredient_objs = [
                Ingredient(name.strip())
                for name in ingredient_list_raw.split(",")
                if name.strip()
            ]

            recipe = Recipe(
                title=row["Name"],
                ingredients=ingredient_objs,
                instructions=row.get("Instructions") or "",
                url=None,
            )

            try:
                recipe.source = "SQL"
            except Exception:
                pass

            recipes.append(recipe)

    finally:
        conn.close()

    return recipes
