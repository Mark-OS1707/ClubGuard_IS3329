import pytest
from app import app

# Set up a test client to make fake requests to the pages
@pytest.fixture # Runs before each test that asks for client
def client():
    app.config["TESTING"] = True # Puts Flask in testing mode so errors show clearly
    with app.test_client() as client: # A fake browser that can visit the pages without running the server
        yield client

# The home page loads and shows the form
def test_home_page_loads(client):
    response = client.get("/") # Opens the home page
    assert response.status_code == 200 # 200 means the page loaded fine
    assert b"Got a suspicious message?" in response.data # Checks the page heading is there

# Checking a message shows the result page with the rule checker's finding
def test_checking_a_message_shows_the_result(client):
    response = client.post("/check", data={"message": "Hi it's Jonny, can you buy some gift cards please?", "sender": "089 555 1234"}) # Submits the form with a scam message from an unknown number
    assert response.status_code == 200 # The result page loaded fine
    assert b"Check result" in response.data # Checks it is the result page
    assert b"From your club profile" in response.data # Checks the rule checker's finding is shown

# An empty message gives a clear error instead of crashing
def test_empty_message_gives_an_error(client):
    response = client.post("/check", data={"message": "", "sender": ""}) # Submits the form with nothing pasted
    assert response.status_code == 400 # 400 means the request was missing something
    assert b"Please paste a message to check." in response.data # Checks the error message is shown