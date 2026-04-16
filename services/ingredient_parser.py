from typing import List
from models import Ingredient
#-------------------------------------------------------------------------------------------------------------------
# services/ingredient_parser.py
# This module handles cleaning and splitting ingredient input text from users
#-------------------------------------------------------------------------------------------------------------------
#-------------------------------------------------------------------------------------------------------------------
# Cleaning and splitting functions
# This function takes raw text the user typed and:
#   - handles None input safely
#   - removes extra spaces
#   - makes everything lower case so matching is easier
#   - returns cleaned version of input text
#-------------------------------------------------------------------------------------------------------------------
# cleans the ingredient text into a string we can use
def clean_text(text: str) -> str:
    """
    Clean the raw ingredient text from the user.
    Removes extra spaces and makes it lower case.
    """
    if text is None:
        return ""

    return text.strip().lower()

#-------------------------------------------------------------------------------------------------------------------
# This turns the cleaned text into a simple list of ingredients

# split_ingredients ()
# This function takes a comma separated string of ingredients and returns a list of cleaned ingredient names
# "eggs, milk , cheese"  -->  ["eggs", "milk", "cheese"]
# It also removes spaces and ignores any empty entry item
#-------------------------------------------------------------------------------------------------------------------
def split_ingredients(text: str) -> List[str]:
    """
    Take a string like 'eggs, milk , cheese'
    and return ['eggs', 'milk', 'cheese'].
    """
    cleaned = clean_text(text)

    if cleaned == "":
        return []

    parts = cleaned.split(",")

    result = []
    for part in parts:
        item = part.strip()
        if item != "":
            result.append(item)

    return result

#-------------------------------------------------------------------------------------------------------------------
# converts the list into ingredient objects for OOP structure

# to_ingredient_objects ()
# This function is for our OOP model
# It takes user raw text input and splits it into ingredient names
# Example:
#  Input: "eggs, milk, cheese"
#  Output: [Ingredient("eggs"), Ingredient("milk"), Ingredient("cheese")]
#-------------------------------------------------------------------------------------------------------------------
def to_ingredient_objects(text: str) -> List[Ingredient]:
    """
    Turn the input text into a list of Ingredient objects.
    """
    names = split_ingredients(text)

    ingredients = []
    for name in names:
        ingredients.append(Ingredient(name))

    return ingredients