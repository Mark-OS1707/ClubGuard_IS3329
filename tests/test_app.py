import pytest
from app import app
from ai_analyzer.llm_client import Mock
import ai_analyzer.analyzer as analyzer

# Set up a test client to make fake requests to the pages
@pytest.fixture # Runs before each test that asks for client
def client(monkeypatch):
    def mock_create_llm_client(config):  # A pretend version of create_llm_client that always gives back the mock
        return Mock()
    monkeypatch.setattr(analyzer, "create_llm_client", mock_create_llm_client)  # In analyzer.py file swap the real one for the pretend one so Groq is never called in tests
    app.config["TESTING"] = True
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

# If the AI is unavailable this means the page shows NOT CHECKED
def test_AI_unavailable_shows_not_checked(client, monkeypatch):
    def broken_create_llm_client(config):  # A pretend AI picker that gives back an AI with a bad reply
        return Mock(reply="This is not JSON")

    monkeypatch.setattr(analyzer, "create_llm_client", broken_create_llm_client)  # Swaps in the broken AI for this test only
    response = client.post("/check", data={"message": "Training is moved to 7pm on Thursday", "sender": ""})
    assert response.status_code == 200 # Page loaded
    assert b"NOT CHECKED" in response.data
    assert b"The AI check is unavailable right now" in response.data
    assert b"LOW RISK" not in response.data
    assert b"Why we think so" not in response.data

# The AI's reasons are labelled as AI-generated so users know they may be wrong
def test_ai_reasons_are_labelled_ai_generated(client):
    response = client.post("/check", data={"message": "Training is moved to 7pm on Thursday", "sender": ""}) # Normal message the fixture's mock AI gives a reason
    assert response.status_code == 200
    assert b"AI-generated" in response.data
    assert b"may be wrong" in response.data

# The home page shows clarity after the walkthrough as Participant 1 and Participant 2 were unsure what to enter
def test_home_page_shows_input_hints(client):
    response = client.get("/")
    assert b"Paste the whole message, including any links." in response.data # Clear its for the meessage box
    assert b"The phone number or email address the message came from." in response.data # Clear its for sender box