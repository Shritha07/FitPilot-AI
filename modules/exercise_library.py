import json
from pathlib import Path
import streamlit as st

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "exercises.json"

def load_exercises():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def render_exercise_library():
    st.subheader("Exercise Library")
    exercises = load_exercises()
    query = st.text_input("Search exercises", placeholder="Try push-up, squat, plank...")
    category = st.selectbox("Filter by category", ["All"] + sorted({x["category"] for x in exercises}))
    level = st.selectbox("Filter by level", ["All", "Beginner", "Intermediate"])
    filtered = [
        x for x in exercises
        if (category == "All" or x["category"] == category)
        and (level == "All" or x["level"] == level)
        and (query.lower() in x["name"].lower() if query else True)
    ]
    if not filtered:
        st.info("No matching exercises found.")
    for item in filtered:
        with st.expander(f'{item["name"]} · {item["level"]}'):
            st.write(f'**Targets:** {item["targets"]}')
            st.write(f'**Equipment:** {item["equipment"]}')
            st.write("**How to do it**")
            st.write(item["instructions"])
            st.write(f'**Common mistake:** {item["common_mistake"]}')
            st.write(f'**Safety:** {item["safety"]}')
