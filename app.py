import streamlit as st
from dotenv import load_dotenv

from config import APP_NAME
from database.db import init_db
from modules.fitness_chat import render_fitness_chat
from modules.workout_planner import render_workout_planner
from modules.exercise_library import render_exercise_library
from modules.progress_tracker import render_progress_tracker
from modules.nutrition import render_nutrition

load_dotenv()
st.set_page_config(page_title=APP_NAME, page_icon="🏋️", layout="wide")

def apply_styles():
    st.markdown("""
    <style>
      .block-container {padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1200px;}
      [data-testid="stSidebar"] {border-right: 1px solid rgba(128,128,128,.2);}
      .hero {padding: 1.5rem 1.7rem; border-radius: 18px;
             background: linear-gradient(120deg,#142b35,#23645c); color: white;
             margin-bottom: 1.2rem;}
      .hero h1 {margin:0 0 .35rem 0; color:white;}
      .hero p {margin:0; opacity:.88;}
      div[data-testid="stMetric"] {border:1px solid rgba(128,128,128,.22);
          padding: .8rem; border-radius: 12px;}
      .small-muted {color: #89939a; font-size: .88rem;}
    </style>
    """, unsafe_allow_html=True)

def main():
    init_db()
    apply_styles()

    with st.sidebar:
        st.markdown("# 🏋️ FitPilot AI")
        st.caption("Your personal fitness companion")
        page = st.radio(
            "Navigation",
            ["Dashboard", "AI Fitness Chat", "Workout Planner",
             "Exercise Library", "Progress Tracker", "Nutrition Guidance"],
            label_visibility="collapsed"
        )
        st.divider()
        st.caption("General fitness education only. Not a medical service.")

    st.markdown(
        '<div class="hero"><h1>FitPilot AI</h1>'
        '<p>Build consistent habits with practical, personalized fitness guidance.</p></div>',
        unsafe_allow_html=True
    )

    if page == "Dashboard":
        st.subheader("Your fitness workspace")
        c1, c2, c3 = st.columns(3)
        c1.metric("Plan your week", "Workout Planner")
        c2.metric("Learn movements", "Exercise Library")
        c3.metric("Build consistency", "Progress Tracker")
        st.markdown("### Start here")
        st.write("1. Set your fitness profile in **Workout Planner**.")
        st.write("2. Generate a routine that matches your experience, schedule and equipment.")
        st.write("3. Ask the AI questions or log completed sessions.")
        st.info("Start conservatively. Stop exercising if you experience pain, dizziness, chest discomfort or unusual breathlessness.")
    elif page == "AI Fitness Chat":
        render_fitness_chat()
    elif page == "Workout Planner":
        render_workout_planner()
    elif page == "Exercise Library":
        render_exercise_library()
    elif page == "Progress Tracker":
        render_progress_tracker()
    elif page == "Nutrition Guidance":
        render_nutrition()

if __name__ == "__main__":
    main()
