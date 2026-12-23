from datetime import date, timedelta
import streamlit as st
import pandas as pd
from database.db import add_workout, get_workouts

def render_progress_tracker():
    st.subheader("Progress Tracker")
    with st.form("log_workout"):
        workout_date = st.date_input("Workout date", value=date.today())
        workout_name = st.text_input("Workout", placeholder="e.g. Full body strength")
        minutes = st.number_input("Duration (minutes)", min_value=1, max_value=300, value=30)
        notes = st.text_input("Notes (optional)")
        submitted = st.form_submit_button("Save workout", type="primary")
    if submitted:
        if not workout_name.strip():
            st.error("Enter a workout name.")
        else:
            add_workout(workout_date.isoformat(), workout_name.strip(), int(minutes), notes.strip())
            st.success("Workout saved.")

    rows = get_workouts()
    if not rows:
        st.info("No workouts logged yet. Save your first completed session above.")
        return

    df = pd.DataFrame(rows, columns=["Date", "Workout", "Minutes", "Notes"])
    df["Date"] = pd.to_datetime(df["Date"])
    st.markdown("### Recent activity")
    st.dataframe(df.sort_values("Date", ascending=False), use_container_width=True, hide_index=True)
    total_minutes = int(df["Minutes"].sum())
    st.metric("Total recorded workout time", f"{total_minutes} min")
    recent = df[df["Date"] >= pd.Timestamp(date.today() - timedelta(days=6))]
    st.metric("Sessions in the last 7 days", len(recent))
    chart = df.groupby(df["Date"].dt.date)["Minutes"].sum().sort_index()
    st.markdown("### Workout minutes by day")
    st.bar_chart(chart)
