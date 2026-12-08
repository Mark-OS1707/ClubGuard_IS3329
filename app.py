# The Flask routes act as a simplified API gateway
from flask import Flask, render_template, request # Flask for making the web page, render_template for HTML page and request for what is typed in the form
from user_access.user_and_access_service import verify_user # The mocked user and access component
from message_check.message_check_service import check_message # The message check component that runs the check
import logging
import os

app = Flask(__name__) # Creating the Flask app

@app.route("/") # The home page that the user goes to
def index():
    return render_template("index.html") # The page where the message is pasted

# Runs when the "Check this message" is clicked
@app.route("/check", methods = ["POST"])
def check():
    user = verify_user() # Gets the demo user
    message = request.form.get("message", "").strip() # Reads the pasted message removing extra spaces
    sender = request.form.get("sender", "").strip() # Reads who sent it
    if not message: # If the message box was left empty
        return render_template("index.html", error = "Please paste a message to check."), 400 # Shows the page again with an error
    result = check_message(message, sender, user.club_id) # Checks the message for the user's club
    return render_template("result.html", result = result, message = message) # Shows the risk, reasons and findings

if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True) # Makes the logs folder if it is not there yet
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s", # Each line shows the time, level, where it came from and what happened
                        handlers=[logging.FileHandler("logs/clubguard.log", encoding="utf-8"), # Writes the log to the file
                                  logging.StreamHandler()]) # Also shows it in the terminal so the link and messages still appear
    app.run(debug=True)