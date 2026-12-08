from club_profile.club_profile_service import get_profile
from rule_checker.checker import check_rules
from ai_analyzer.analyzer import analyse
import logging

logger = logging.getLogger(__name__) # Logger used for logging AI failures

def check_message(message, sender, club_id, llm = None):
    profile = get_profile(club_id) # Getting the club details for Westeros
    findings = check_rules(message, profile, sender) # Runs the checkers of who the sender is and the link of the sending
    try:
        ai_result = analyse(message, profile, findings, llm = llm) # Ai analyse's providing the message, profile and the findings
    except Exception as error:  # If anything goes wrong with the AI the app does not crash. e.g. timeout
        logger.warning("AI check failed: %s", type(error).__name__)
        if findings:
            # The rule checker still found something that could be a scam
            risk = "MEDIUM"  # Still a warning even without the AI
        else:  # No findings and no AI answer
            risk = "NOT CHECKED"  # Can't tell so never say low
        return {"risk": risk,  # Returns the result without the AI
                "reasons": [],
                "findings": findings,
                "ai_available": False, }
    risk = ai_result["risk"]  # The AI's risk level
    if findings and risk == "LOW":  # The rule checker found something but the AI says low
        risk = "MEDIUM"  # Never lower than medium even if the AI was tricked
    return {"risk": risk,  # Returns the combined result of risk, reasons and findings
            "reasons": ai_result["reasons"],
            "findings": findings,
            "ai_available": True}