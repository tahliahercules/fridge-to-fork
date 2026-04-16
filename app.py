#--------------------------------------------------------------------------------------------------------------
# File: app.py
# Description: Main application file for the web service. Using Flask Framework for our Fridge To Fork Project.
# It connects various modules and handles routing.
#  - Loads home page
#  - Takes ingredients that user has inputed
#  - Sends ingredients to our matching + parsing modules
#  - Displays the recipe results from our (SQL database + API) to user
#--------------------------------------------------------------------------------------------------------------

from flask import Flask, render_template, request, jsonify
from db import get_all_recipes
from services.ingredient_parser import (
    split_ingredients,
    to_ingredient_objects,
)
from services.matching import find_recipes
#--------------------------------------------------------------------------------------------------------------
# Importing custom modules we wrote inside the "services" folder
# This helps us to clean up the ingredient text and find matching recipes for the user
#------------------------------------------------------------------------------------------
app = Flask(__name__)

#--------------------------------------------------------------------------------------------------------------
# Creating the Flask application. This is required so Flask knows this is our web application
#--------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------------
# Loading settings from config.py file
# We used try and except block to handle any errors that may occur during loading
# The web application will still run with default settings if config loading fails,
# so we can ignore the error safely
#--------------------------------------------------------------------------------------------------------------
try:
    import config
    app.config.from_object("config")
except ImportError:
    # Safe fallback if config doesn't exist yet
    pass

#--------------------------------------------------------------------------------------------------------------
# Route 1: JSON API search endpoint
# Example: /api/search?ingredients=tomato,cheese,basil
# This returns a JSON response with matching recipes, instead of an HTML page
#--------------------------------------------------------------------------------------------------------------

@app.route("/api/search", methods=["GET"])
def api_search():
    
    raw_text = request.args.get("ingredients", "")
    cuisine = request.args.get("cuisine")

    if cuisine in ("", "ANY", None):
        cuisine = None

    ingredient_names = split_ingredients(raw_text)

    if not ingredient_names:
        return jsonify({"error": "No ingredients provided"}), 400

    recipe_objects = find_recipes(ingredient_names, cuisine)
    recipes = [r.to_dict() for r in recipe_objects]

    return jsonify({
        "ingredients": ingredient_names,
        "cuisine": cuisine,
        "recipes": recipes,
    })

#--------------------------------------------------------------------------------------------------------------
# Route 2: Home page route (GET request)
# This loads the home page with the ingredient input form for the user
#  Home page: shows the ingredient input form.
#    - with ingredient input box
#    - with submit button
#    - User inputs ingredients they have in their fridge
#    - Submits the form to search for recipes
#--------------------------------------------------------------------------------------------------------------

@app.route("/", methods=["GET"])
def home():
    return render_template("home.html")

@app.route("/about", methods=["GET"])
def about():
    return render_template("about.html")

@app.route("/recipes", methods=["GET"])
def all_recipes():
    recipe_objects = get_all_recipes()
    recipes = [r.to_dict() for r in recipe_objects]
    return render_template("all_recipes.html", recipes=recipes)

#--------------------------------------------------------------------------------------------------------------
# This handles the submission form from the home page
# It processes:
#   1. Reads ingredients + cuisine from the form
#   2. Cleans and splits the ingredients
#   3. Finds matching recipes using our matching module
#   4. Displays the results page with the found recipes
#--------------------------------------------------------------------------------------------------------------

@app.route("/search", methods=["POST"])
def search():
    """
    Handles the ingredient search form submission.
    Uses the ingredient parser to clean and split the input,
    then calls the matching service to find recipes.
    """
    try:
        raw_text = request.form.get("ingredients", "")
        cuisine = request.form.get("cuisine")  # NEW

        # Convert "any" selection to None (no filter)
        if cuisine == "ANY" or cuisine == "" or cuisine is None:
            cuisine = None

        # Use parser logic
        ingredient_names = split_ingredients(raw_text)

        if not ingredient_names:
            return render_template(
                "home.html",
                error="Please enter at least one ingredient."
            )

        ingredient_objects = to_ingredient_objects(raw_text)

        # Pass cuisine into matching
        recipe_objects = find_recipes(ingredient_names, cuisine)

        recipes = [r.to_dict() for r in recipe_objects]

        return render_template(
            "results.html",
            ingredients=ingredient_objects,
            recipes=recipes,
            cuisine=cuisine,
        )

    except Exception as e:
        print("Error in /search route:", e)
        return render_template(
            "home.html",
            error="Something went wrong. Please try again."
        )


if __name__ == "__main__":
    app.run(debug=True)