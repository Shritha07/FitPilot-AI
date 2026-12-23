import streamlit as st
from services.groq_service import chat_completion
from services.safety_validator import safety_notice

NUTRITION_SYSTEM = """
You provide general, evidence-informed nutrition education for healthy adults.
Do not diagnose conditions, prescribe therapeutic diets, set aggressive calorie
targets, recommend fasting extremes, supplements as necessary, or advise
dehydration. Encourage varied meals, adequate fluids, and sustainable habits.
For pregnancy, eating disorders, chronic disease, medication interactions, or
other clinical needs, recommend an appropriately qualified healthcare
professional or registered dietitian. Do not make medical claims.
"""

def render_nutrition():
    st.subheader("General Nutrition Guidance")
    st.caption("Educational information only; not a personalized medical diet.")
    question = st.text_area("What would you like help with?", placeholder="e.g. What makes a balanced post-workout meal?")
    if st.button("Get guidance", type="primary"):
        if not question.strip():
            st.warning("Enter a question first.")
        else:
            notice = safety_notice(question)
            if notice:
                st.warning(notice)
            else:
                with st.spinner("Preparing guidance..."):
                    try:
                        result = chat_completion(
                            NUTRITION_SYSTEM,
                            [{"role": "user", "content": question}],
                            temperature=0.2,
                            max_tokens=700,
                        )
                        st.markdown(result)
                    except Exception as exc:
                        st.error(f"AI service error: {exc}")
