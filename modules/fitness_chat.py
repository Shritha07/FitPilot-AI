import streamlit as st
from services.groq_service import chat_completion
from services.safety_validator import safety_notice

SYSTEM_PROMPT = """
You are FitPilot AI, a cautious general-fitness education assistant.
Give practical, beginner-accessible guidance. Ask a concise clarifying question
when key context is missing. Do not diagnose, prescribe treatment, or claim to
replace a clinician or certified trainer. Do not recommend extreme dieting,
dehydration, performance-enhancing drugs, or exercising through pain.
For chest pain, fainting, severe shortness of breath, or severe sudden symptoms
during exercise, tell the user to stop and seek urgent medical care.
When giving a routine, include warm-up, sets/reps or duration, rest, progression,
and easier alternatives. State assumptions and avoid guarantees.
"""

def render_fitness_chat():
    st.subheader("AI Fitness Chat")
    st.caption("Ask about exercise technique, training structure, recovery and general fitness.")
    if "fitness_messages" not in st.session_state:
        st.session_state.fitness_messages = []

    col1, col2 = st.columns([5, 1])
    with col2:
        if st.button("Clear chat", use_container_width=True):
            st.session_state.fitness_messages = []
            st.rerun()

    for msg in st.session_state.fitness_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    prompt = st.chat_input("Ask a fitness question...")
    if prompt:
        notice = safety_notice(prompt)
        st.session_state.fitness_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            if notice:
                answer = notice
                st.warning(answer)
            else:
                history = st.session_state.fitness_messages[-12:]
                try:
                    answer = chat_completion(
                        system_prompt=SYSTEM_PROMPT,
                        messages=history,
                        temperature=0.2,
                        max_tokens=900,
                    )
                    st.markdown(answer)
                except Exception as exc:
                    answer = f"AI service error: {exc}"
                    st.error(answer)
        st.session_state.fitness_messages.append({"role": "assistant", "content": answer})
