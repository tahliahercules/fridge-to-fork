from services.ingredient_parser import clean_text, split_ingredients, to_ingredient_objects
from models import Ingredient


def test_clean_text_trims_and_lowercases():
    text = "  Eggs AND MILK  "
    result = clean_text(text)
    assert result == "eggs and milk"


def test_clean_text_none_returns_empty_string():
    result = clean_text(None)
    assert result == ""


def test_split_ingredients_basic():
    text = "eggs, milk ,  cheese"
    result = split_ingredients(text)
    assert result == ["eggs", "milk", "cheese"]


def test_split_ingredients_ignores_empty_items():
    text = "eggs, ,  milk,   , cheese"
    result = split_ingredients(text)
    assert result == ["eggs", "milk", "cheese"]


def test_split_ingredients_empty_string_returns_empty_list():
    result = split_ingredients("")
    assert result == []


def test_to_ingredient_objects_lowercases_and_trims():
    text = "  Eggs  ,  MILK "
    objs = to_ingredient_objects(text)
    names = [o.name for o in objs]
    assert names == ["eggs", "milk"]


def test_to_ingredient_objects_returns_ingredient_instances():
    text = "eggs, milk"
    objs = to_ingredient_objects(text)
    assert all(isinstance(o, Ingredient) for o in objs)