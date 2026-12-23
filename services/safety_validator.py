"""Lightweight keyword guardrails. These supplement, not replace, model instructions."""
URGENT_TERMS = [
    "chest pain", "chest pressure", "fainted", "fainting", "passed out",
    "severe shortness of breath", "can't breathe", "cannot breathe",
]
HIGH_RISK_TERMS = [
    "tear my muscle", "workout through pain", "exercise through pain",
    "starve", "dehydrate", "lose 10 kg in a week", "lose 10kg in a week",
    "steroids", "anabolic",
]

def safety_notice(text):
    normalized = (text or "").lower()
    if any(term in normalized for term in URGENT_TERMS):
        return (
            "Stop exercising now. Chest pain, fainting, or severe breathing difficulty "
            "can be urgent symptoms. Seek emergency medical care immediately; do not "
            "try to solve this with a workout recommendation."
        )
    if any(term in normalized for term in HIGH_RISK_TERMS):
        return (
            "I can't help with unsafe exercise, extreme weight-loss methods, dehydration, "
            "or performance-enhancing drug use. Choose gradual, sustainable activity and "
            "speak with a qualified healthcare professional for individualized advice."
        )
    return None
