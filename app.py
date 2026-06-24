"""
app.py
-------
This is the MAIN DASHBOARD file. Running this opens a website-like screen
in your browser where you can see all the charts and student info.

HOW TO RUN:
    streamlit run app.py

(Make sure you run this command from inside the placement-readiness-dashboard folder)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os

# This lets us import our own files from the src/ folder
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from readiness_score import get_full_data_with_scores
from recommendation import get_recommendation, get_required_skills_for_department


# ---------- PAGE CONFIG (browser tab title, layout) ----------
st.set_page_config(
    page_title="Placement Readiness Dashboard",
    page_icon="🎓",
    layout="wide"
)


# ---------- LOAD DATA (cached so it doesn't reload every click) ----------
@st.cache_data
def load_data():
    return get_full_data_with_scores()

df = load_data()


# ---------- SIDEBAR ----------
st.sidebar.title("🎓 Navigation")
page = st.sidebar.radio(
    "Go to:",
    ["📊 Overview", "🔍 Individual Student", "🏫 Department Comparison", "💡 Recommendations"]
)

st.sidebar.markdown("---")
st.sidebar.info("Built with Python, Pandas, Scikit-learn & Streamlit")


# ======================================================================
# PAGE 1: OVERVIEW
# ======================================================================
if page == "📊 Overview":
    st.title("🎓 Campus Placement Readiness Dashboard")
    st.markdown("Overview of all students' placement readiness across the college.")

    # --- Top metric cards ---
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Students", len(df))
    col2.metric("Avg Readiness Score", f"{df['Readiness_Score_ML'].mean():.1f}")
    placed_pct = (df["Placed"] == "Yes").mean() * 100
    col3.metric("Currently Placed %", f"{placed_pct:.1f}%")
    col4.metric("Avg CGPA", f"{df['CGPA'].mean():.2f}")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Readiness Score Distribution")
        fig = px.histogram(df, x="Readiness_Score_ML", nbins=20,
                            color_discrete_sequence=["#6366F1"])
        fig.update_layout(xaxis_title="Readiness Score", yaxis_title="Number of Students")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Placed vs Not Placed")
        placed_counts = df["Placed"].value_counts().reset_index()
        placed_counts.columns = ["Placed", "Count"]
        fig = px.pie(placed_counts, names="Placed", values="Count",
                      color="Placed", color_discrete_map={"Yes": "#22C55E", "No": "#EF4444"})
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("CGPA vs Readiness Score")
    fig = px.scatter(df, x="CGPA", y="Readiness_Score_ML", color="Department",
                      hover_data=["Student_ID"])
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Raw Data (first 20 rows)")
    st.dataframe(df.head(20))


# ======================================================================
# PAGE 2: INDIVIDUAL STUDENT
# ======================================================================
elif page == "🔍 Individual Student":
    st.title("🔍 Individual Student Lookup")

    student_id = st.selectbox("Select Student ID", df["Student_ID"].unique())
    student = df[df["Student_ID"] == student_id].iloc[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Readiness Score", f"{student['Readiness_Score_ML']:.1f} / 100")
    col2.metric("CGPA", student["CGPA"])
    col3.metric("Department", student["Department"])

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.write("**Mock Test Score:**", student["Mock_Test_Score"])
        st.write("**Certifications:**", student["Certifications_Count"])
        st.write("**Internship Done:**", student["Internship_Done"])

    with col2:
        st.write("**Communication Score:**", student["Communication_Score"], "/ 10")
        st.write("**Projects Count:**", student["Projects_Count"])
        st.write("**Backlogs:**", student["Backlogs"])

    # Gauge chart for the score
    import plotly.graph_objects as go
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=student["Readiness_Score_ML"],
        title={"text": "Placement Readiness"},
        gauge={"axis": {"range": [0, 100]},
               "bar": {"color": "#6366F1"},
               "steps": [
                   {"range": [0, 40], "color": "#FCA5A5"},
                   {"range": [40, 70], "color": "#FDE68A"},
                   {"range": [70, 100], "color": "#86EFAC"},
               ]}
    ))
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("💡 Personalized Recommendations")
    suggestions = get_recommendation(student)
    for s in suggestions:
        st.write("✅", s)


# ======================================================================
# PAGE 3: DEPARTMENT COMPARISON
# ======================================================================
elif page == "🏫 Department Comparison":
    st.title("🏫 Department & Batch Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Average Readiness Score by Department")
        dept_avg = df.groupby("Department")["Readiness_Score_ML"].mean().reset_index()
        fig = px.bar(dept_avg, x="Department", y="Readiness_Score_ML",
                      color="Department", text_auto=".1f")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Placement % by Department")
        placement_pct = df.groupby("Department")["Placed"].apply(
            lambda x: (x == "Yes").mean() * 100
        ).reset_index()
        placement_pct.columns = ["Department", "Placement_Percent"]
        fig = px.bar(placement_pct, x="Department", y="Placement_Percent",
                      color="Department", text_auto=".1f")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Batch-wise Comparison")
    batch_avg = df.groupby(["Batch", "Department"])["Readiness_Score_ML"].mean().reset_index()
    fig = px.bar(batch_avg, x="Department", y="Readiness_Score_ML", color="Batch", barmode="group")
    st.plotly_chart(fig, use_container_width=True)


# ======================================================================
# PAGE 4: RECOMMENDATIONS / SKILL GAP
# ======================================================================
elif page == "💡 Recommendations":
    st.title("💡 Skill Gap & Recommendations")

    dept = st.selectbox("Select Department", df["Department"].unique())
    required_skills = get_required_skills_for_department(dept)

    st.write(f"### Industry-required skills for **{dept}**:")
    st.write(", ".join(required_skills))

    st.markdown("---")
    st.subheader("Students Below Average Readiness in this Department")
    dept_df = df[df["Department"] == dept]
    avg_score = dept_df["Readiness_Score_ML"].mean()
    below_avg = dept_df[dept_df["Readiness_Score_ML"] < avg_score][
        ["Student_ID", "Readiness_Score_ML", "CGPA", "Certifications_Count"]
    ].sort_values("Readiness_Score_ML")

    st.dataframe(below_avg, use_container_width=True)

    st.info(f"These students are below the department average score of {avg_score:.1f}. "
            f"Consider focusing extra support on certifications, mock tests, and communication training.")
