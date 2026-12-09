import csv
import json
import time
from pathlib import Path
from club_profile.club_profile_service import get_profile
from rule_checker.checker import check_rules
from ai_analyzer.analyzer import analyse

evaluation_folder = Path(__file__).parent # Where the messages and results are of the tests
RUNS = 3 # Each message checked three times

def passes(label, risks):
    if "ERROR" in risks: # The AI failed to answer on one of the three runs
        return False
    if label == "scam":
        return "LOW" not in risks # A known scam is never rated low
    if label == "genuine":
        return "HIGH" not in risks # A genuine message is never rated high
    return not ("LOW" in risks and "HIGH" in risks) # Borderline can move between neighbouring levels but never skip from low to high, high to low, so skipping two levels

def main():
    with open(evaluation_folder / "test_messages.json", encoding="utf-8") as f: # Opens the 15 messages
        messages = json.load(f)
    profile = get_profile("westeros-rfc") # Gets the club details for Westeros
    rows = [] # Results
    for m in messages: # Goes through each message
        findings = check_rules(m["message"], profile, m["sender"])
        risks = []
        for run in range(RUNS): # Checks the same message three times
            try:
                risks.append(analyse(m["message"], profile, findings)["risk"]) # Asks the real AI
            except Exception as error: # The AI failed on this run
                risks.append("ERROR")
                print(f"  Message {m['id']} run {run + 1} failed: {type(error).__name__}")
            time.sleep(2) # Pause to try not hit the groq limit
        result = "PASS" if passes(m["label"], risks) else "FAIL"
        consistent = "Yes" if len(set(risks)) == 1 else "No"
        print(f"{m['id']:>2} {m['label']:<10} {risks} {result} consistent={consistent}")
        rows.append([m["id"], m["label"], m["scenario"], *risks, consistent, result])

    with open(evaluation_folder / "results.csv", "w", newline="", encoding="utf-8") as f: # Saves the results table
        writer = csv.writer(f)
        writer.writerow(["id", "label", "scenario", "run 1", "run 2", "run 3", "consistent", "result"])
        writer.writerows(rows)

    passed = sum(1 for row in rows if row[-1] == "PASS")
    print(f"\n{passed} of {len(rows)} messages passed. Results saved to evaluation/results.csv")

if __name__ == "__main__":
    main()