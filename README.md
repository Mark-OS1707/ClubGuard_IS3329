### ClubGuard – Scam checker for grassroot sport organisations

- **Student:** Mark O’Sullivan 
- **Student number:** 124369726
- **Module:** IS3329 - Emerging Technology Application Project
- **Deliverable:** 2 
- **GitHub:** https://github.com/Mark-OS1707/ClubGuard_IS3329
- **Last updated:** 29/11/2026

### Technology Stack 
- **Backend:** Python 3.11+, Flask
- **Data:** JSON file which contains the club profile data
- **AI:** Mock AI in D2 (Groq in D3) behind an abstract class
- **Testing:** pytest
- **Frontend:** HTML, Bootstrap 5.3.2

### System Description
This program helps grassroot sport organisations to check the risk level of a message that a member or volunteer of a club receives. Scammers pretend to be a club officer and ask for money through fake links. ClubGuard is designed to provide a risk threat level of low, medium and high with reasons behind it using AI and rule checking based on club details. The data in the prototype is synthetic in accordance with the brief, based off the imaginary rugby club of Westeros RFC. 

### How the program works
The volunteer pastes the message into the text box and can add who sent it. This is by email or number they would have received it from. When they click check this message:
1. The club profile for Westeros RFC is loaded from a JSON file.
2. The rule checker runs basic checks without AI, for example does the sender match the officer the message claims to be from.
3. The AI analyser builds a prompt from the message, the club profile and the rule checker's findings and asks the AI for a risk level and reasons.
4. The result page shows the risk level and reasons.


#### Deliverable 2 is a shell
- The AI is mocked in Deliverable 2, so every result is medium risk with the same reason. The rule checker's findings are real based off the club profile data.
- See the technical document for the deviation log.
- All components from deliverable 1 architecture exist behind its interface. The main flow runs from start to finish but some parts are mocked or deferred which is explained in the technical document.


### Steps for the running it
#### Requires Python 3.11 or newer.
1. Open the project folder in a terminal.
2. In PyCharm, open the project and use the Terminal tab.
3. Create and activate a virtual environment

#### Windows:
- python -m venv .venv
- .venv\Scripts\activate
- If PowerShell blocks the activate command, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first, then try again.

#### Mac / Linux:
- python3 -m venv .venv
- source .venv/bin/activate

4. Install the requirements 

pip install -r requirements.txt
5. Run the application

python app.py

6.	Access the application Open your browser and go to: http://127.0.0.1:5000 
7.	To stop it: Press Ctrl+C in the terminal to stop it.

No API key or .env file is needed for Deliverable 2, because the AI is mocked.

### When you run the program, you can:
1.	Paste a suspicious message into the text box.
2.	Optionally enter the sender's phone number or email address.
3.	Click Check this message.
4.	See the risk level, the club profile findings and the AI analysis.
5.	Click Check another message to go back.

### Example message to try
- **Paste in the box:** Hi it's Jonny, can you buy some gift cards please?
- **Number:** 089 254 5555
- **Expected Result:** The sender doesn't match the club profile

### To test the application
**Run tests:** pytest
#### Tests
- **test_club_profile.py:** 2 tests
- **test_rule_checker.py:** 6 tests
- **test_ai_analyzer.py:** 5 tests
- **test_message_check.py:** 2 tests
- **test_app.py:** 3 tests

### References and AI Statement
#### Bootstrap
- **URL:** https://getbootstrap.com/docs/5.3/
- **Used for:** Bootstrap CSS link, layout and form classes in the templates
- Implemented into base.html, index.html and result.html

#### Python Regular Expression HOWTO
- **URL:** https://docs.python.org/3.11/howto/regex.html
- **Used for:** finding links and comparing phone numbers in rule_checker/checker.py

#### Python abc - Abstract Base Classes
- **URL:** https://docs.python.org/3.11/library/abc.html
- **Used for:** the Template_ai abstract class in ai_analyzer/llm_client.py

#### Groq documentation
- **URL:** https://console.groq.com/docs/openai
- **Used for:** the base_url and model name in ai_analyzer/config.json (In Deliverable 3)

#### KDnuggets - 5 Free LLM API Providers You Can Use in 2026
- **URL:** https://www.kdnuggets.com/5-free-llm-api-providers-you-can-use-in-2026
- **Used for:** choosing Groq as the LLM provider, because it has a free tier including the gpt-oss-20b model. Google Gemini was considered as an alternative as also a free option but Groq offers better speed.

#### pip Requirements File Format
- **URL:** https://pip.pypa.io/en/stable/reference/requirements-file-format/
- **Used for:** requirements.txt

### AI Generative Statement
I used Claude to help me write the code for the project. I would first try to write the code myself based off techniques learned in IS2208 and IS2209 last year, and then Claude would help me mould it into what was needed for the project. This allowed me to understand all the code in the project, be able to comment all the code in the project through understanding it and also give me the opportunity for me to write code in the project too. 

**Submitted for Assessment:** IS3329 Module Deliverable 2 

**Submission Date:** 29/11/2026

**Student:** Mark O’Sullivan