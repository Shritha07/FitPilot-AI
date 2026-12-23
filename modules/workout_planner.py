import json
import streamlit as st
from services.fitness_engine import generate_workout_plan

def render_workout_planner():
    st.subheader("Personalized Workout Planner")
    st.write("Provide the details below. Avoid entering medical or highly sensitive information.")
    with st.form("workout_profile"):
        a, b = st.columns(2)
        with a:
            goal = st.selectbox("Primary goal", ["General fitness", "Strength", "Muscle building", "Improve endurance", "Weight management"])
            level = st.selectbox("Experience", ["Beginner", "Intermediate", "Advanced"])
            location = st.selectbox("Workout location", ["Home", "Gym", "Outdoors"])
            days = st.slider("Training days per week", 1, 6, 3)
        with b:
            duration = st.selectbox("Time per session", [20, 30, 45, 60, 75], index=2)
            equipment = st.multiselect("Available equipment", ["None/bodyweight", "Resistance bands", "Dumbbells", "Barbell", "Gym machines", "Bench", "Cardio machine"], default=["None/bodyweight"])
            limitations = st.text_input("Movement limitations (optional)", placeholder="e.g. avoid jumping; leave blank if none")
            age_group = st.selectbox("Age range", ["Under 18", "18–29", "30–44", "45–59", "60+"])
        submitted = st.form_submit_button("Generate my workout plan", type="primary")

    if submitted:
        if age_group == "Under 18":
            st.warning("For users under 18, training should be age-appropriate and supervised by a qualified adult or coach. This planner will not generate an unsupervised training prescription.")
        else:
            profile = {
                "goal": goal, "level": level, "location": location,
                "days_per_week": days, "session_minutes": duration,
                "equipment": equipment or ["None/bodyweight"],
                "limitations": limitations or "Not specified",
                "age_group": age_group,
            }
            with st.spinner("Creating a practical plan..."):
                try:
                    plan = generate_workout_plan(profile)
                    st.session_state.generated_plan = plan
                    st.session_state.generated_profile = profile
                except Exception as exc:
                    st.error(f"Could not generate a plan: {exc}")

    if st.session_state.get("generated_plan"):
        st.divider()
        st.markdown("### Your generated plan")
        st.markdown(st.session_state.generated_plan)
        st.caption("Review the plan before use. Start with manageable effort and adjust based on recovery and comfort.")
