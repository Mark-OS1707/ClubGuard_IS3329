from abc import ABC, abstractmethod
import json
from pathlib import Path
import os
from dotenv import load_dotenv
from openai import OpenAI

class Template_ai(ABC):  # The template every AI client must follow
    @abstractmethod # Compulsory
    def ask(self, prompt): # The rule is AI must have an ask that takes the prompt
        pass

class Mock(Template_ai):  # Mock AI used in the tests so the real AI is never called
    def __init__(self, reply=None):  # a test can hand in its own reply
        self.reply = reply

    def ask(self, prompt): # The ask function from above that the template says must follow
        if self.reply is not None:  # if a test gave a reply use that reply
            return self.reply
        return json.dumps({  # Else use the normal reply
            "risk": "Medium",
            "reasons": ["This is a mock reply used in the automated tests so the real AI is not called"]
        })

class Groq_client(Template_ai):  # The proper AI
    def __init__(self, config):  # Getting the settings from config.json file
        load_dotenv()  # Reads the .env file and loads the API key inside it
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:  # If there is no API key in .env raise a value error
            raise ValueError("GROQ API key is missing. Like shown in the .env.example file copy that to .env and add your own key that you have created.")
        self.model = config["model"]  # Which AI model to use from config.json
        self.temperature = config["temperature"]  # Low number to bring consistency to answers
        self.client = OpenAI(api_key=api_key, base_url=config["base_url"], timeout=config["timeout"])  # Connects to Groq

    def ask(self, prompt):  # Asks AI the question
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],  # Sends the prompt
            temperature=self.temperature,
            response_format={"type": "json_object"},  # Asks Groq to reply in JSON structure
        )
        return response.choices[0].message.content  # Gives back just the AI's text reply

config_file = Path(__file__).parent / "config.json" # finds config.json file
def load_config(): # Reads the settings from the config.json file
    with open(config_file, encoding="utf-8") as f: #Opens the file
        return json.load(f) # Loads it into python data

def create_llm_client(config): # Decides which AI to use based on the provider in config.json file
    if config["provider"] == "mock":
        return Mock() # Ue the mock if the  config.json keys value is mock
    if config["provider"] == "groq":
        return Groq_client(config)  # Use the real AI if it says groq
    raise ValueError(f"Unknown AI provider '{config['provider']}' in config.json.") # Anything else is an error