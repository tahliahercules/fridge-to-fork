from services.matching import find_recipes


def test_find_recipes_returns_list_for_known_ingredient():
    """
    Integration-style test:
    For a common ingredient like 'eggs', we expect at least one recipe
    from the DB or API (assuming DB + API are configured).
    """
    recipes = find_recipes(["eggs"])
    assert isinstance(recipes, list)
    assert len(recipes) >= 1

    # basic sanity check on the first recipe
    first = recipes[0]
    assert hasattr(first, "title")
    assert isinstance(first.title, str)


def test_find_recipes_with_unknown_ingredient_does_not_crash():
    """
    For a nonsense ingredient, we mainly care that the function
    does not raise an exception and still returns a list.
    """
    recipes = find_recipes(["thisisnotarealingredientxxx"])
    assert isinstance(recipes, list)