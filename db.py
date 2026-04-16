#--------------------------------------------------------------------------------------------------------------
# db.py
# This file interacts to the MYSQL database to get recipes based on ingredients
# It:
#  - connects to the Recipe_generator database
#  - runs a query to find recipes that match the input ingredients by the user
#  - converts the rows from SQL data into Recipe and Ingredient objects (OOP)
#--------------------------------------------------------------------------------------------------------------

import mysql.connector
from typing import Iterable, List

from models import Recipe, Ingredient

#--------------------------------------------------------------------------------------------------------------
#SQL DATABASE CONNECTION
# This function creates and returns a connection to the MySQL database used by this project
# The purpose of this function is to encapsulate the connection logic in one place,
# so that other functions can easily get a database connection.
# How it works:
#  - myql.connector.connect() connects to the local MySQL server
#  - host="localhost" means it's connecting to the local machine
#  - user and password should match your MySQL Workbench credentials
#  - database="Recipe_generator" specifies which database to use
#--------------------------------------------------------------------------------------------------------------

def get_connection():
    """
    Create a connection to the MySQL database.

    Uses the same username/password as your MySQL Workbench
    'Local instance 3306' connection.
    """
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",  # <-- Change this to your MySQL root password
        database="Recipe_generator"
    )

#--------------------------------------------------------------------------------------------------------------
# find recipes_by_ingredients ()
# What it does:
# - Given a list of ingredient names from the user (e.g., ["tomato", "cheese"]),
#  - With optional cuisine filter (e.g., "Italian"),
# - SQL query finds recipes that use at least one of those ingredients,
# - Returns a list of Recipe objects representing the matching recipes.
# - Key points to note about the implementation used:
#  - lower() is used to make ingredient and cuisine matching case-insensitive
#  - EXISTS subquery checks if the recipe contains any of the requested ingredients
#  - GROUP_CONCAT is used to get all ingredients for each recipe in a single query
#  - Used %s placeholders to safely insert user input into SQL query
#--------------------------------------------------------------------------------------------------------------

def find_recipes_by_ingredients(
    ingredient_names: Iterable[str],
    cuisine: str | None = None,
) -> List[Recipe]:
   
    cleaned = [name.strip().lower() for name in ingredient_names if name.strip()]
    if not cleaned:
        return []

    # e.g. if 3 ingredients -> "%s, %s, %s"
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

    # Optional cuisine filter on the outer query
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
                source="LOCAL",   # 👈 Local DB source
            )
            recipes.append(recipe)
    finally:
        conn.close()

    return recipes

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
            # If you’re using source in your model/to_dict, set it:
            try:
                recipe.source = "SQL"
            except Exception:
                pass

            recipes.append(recipe)

    finally:
        conn.close()

    return recipes