from services.groq_service import chat_completion
from services.safety_validator import safety_notice

WORKOUT_SYSTEM = """
You are a cautious fitness-programming assistant. Create general exercise plans,
not medical rehabilitation plans. Use only the equipment listed by the user.
Make the plan realistic for the stated days and session duration.
Include a short warm-up, each session's exercises with sets/reps or duration,
rest guidance, cool-down, and simple progression guidance. Include easier
alternatives. Do not prescribe maximal lifts, training to failure, extreme
volume, or exercising through pain. If limitations suggest an injury or medical
condition, do not design around it; advise assessment by a qualified professional.
State that the user should stop for pain, dizziness, chest discomfort or unusual
breathlessness. Use clear Markdown headings and a weekly table where useful.
"""

def generate_workout_plan(profile):
    limitations = str(profile.get("limitations", ""))
    notice = safety_notice(limitations)
    if notice:
        raise ValueError("The limitation entered may need professional assessment. " + notice)

    prompt = "Create a weekly workout plan using this profile:\n" + "\n".join(
        f"- {key.replace('_', ' ').title()}: {value}" for key, value in profile.items()
    )
    return chat_completion(
        WORKOUT_SYSTEM,
        [{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=1400,
    )
