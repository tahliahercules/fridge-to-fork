from app import app


def test_home_page_renders_ok():
    """
    Basic smoke test: the home page should load and contain the title.
    """
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"FridgeToFork" in response.data


def test_search_with_empty_ingredients_shows_error_message():
    """
    Submitting an empty form should not crash the app and should
    show our friendly validation message.
    """
    client = app.test_client()
    response = client.post("/search", data={"ingredients": ""})
    assert response.status_code == 200
    assert b"Please enter at least one ingredient" in response.data