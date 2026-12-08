from club_profile.club_profile_service import get_profile
from rule_checker.checker import check_rules
from ai_analyzer.analyzer import analyse

def check_message(message, sender, club_id, llm = None):
    profile = get_profile(club_id) # Getting the club details for Westeros
    findings = check_rules(message, profile, sender) # Runs the checkers of who the sender is and the link of the sending
    try:
        ai_result = analyse(message, profile, findings, llm = llm) # Ai analyse's providing the message, profile and the findings
    except Exception:  # If anything goes wrong with the AI the app does not crash. e.g. If a timeout happens the app doesnt crash
        if findings:  # The rule checker still found something that could be a scam
            risk = "MEDIUM"  # Still a warning even without the AI
        else:  # No findings and no AI answer
            risk = "NOT CHECKED"  # Can't tell so never say low
        return {"risk": risk,  # Returns the result without the AI
                "reasons": [],
                "findings": findings,
                "ai_available": False, }
    return {"risk": ai_result["risk"], # Returns the combined result of risk, reasons and findings
        "reasons": ai_result["reasons"],
        "findings": findings,
        "ai_available": True}