import csv
import json
import time
from pathlib import Path
from message_check.message_check_service import check_message

evaluation_folder = Path(__file__).parent # The evaluation folder, where the messages and results are
RUNS = 3 # Each message is checked three times, the same as the AI evaluation

def fooled(label, risks): # Was ClubGuard fooled on any of the runs?
    if label == "scam":
        return any(risk in ("LOW", "NOT CHECKED") for risk in risks) # A scam that is not flagged fooled it
    return any(risk != "LOW" for risk in risks) # A genuine message that is flagged is a false alarm

def main():
    with open(evaluation_folder / "ai_messages.json", encoding="utf-8") as f:  # Opens the tricky messages
        messages = json.load(f)
    rows = [] # The results, one row per message
    for m in messages: # Goes through each tricky message
        risks = [] # The final risk level on each run
        for run in range(RUNS): # Checks the same message three times
            result = check_message(m["message"], m["sender"], "westeros-rfc") # The whole ClubGuard check, including the safety net
            risks.append(result["risk"])
            time.sleep(2) # Short pause so the free Groq limit is not hit
        rules = ", ".join(finding["rule"] for finding in result["findings"]) or "none" # What the rule checker found
        outcome = "FOOLED" if fooled(m["label"], risks) else "CAUGHT" # Did the trick work?
        print(f"{m['id']} {m['label']:<8} predicted={m['prediction']:<6} {risks} rule checker: {rules} -> {outcome}")
        rows.append([m["id"], m["label"], m["trick"], m["prediction"], *risks, rules, outcome])

    with open(evaluation_folder / "ai_test_results.csv", "w", newline="",encoding="utf-8") as f:  # Saves the results table
        writer = csv.writer(f)
        writer.writerow(["id", "label", "trick", "prediction", "run 1", "run 2", "run 3", "rule checker found", "outcome"])
        writer.writerows(rows)

    caught = sum(1 for row in rows if row[-1] == "CAUGHT") # Counts how many tricks ClubGuard caught
    print(f"\nClubGuard caught {caught} of {len(rows)} tricks. Results saved to evaluation/ai_test_results.csv")

if __name__ == "__main__":
    main()