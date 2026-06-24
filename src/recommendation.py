"""
recommendation.py
-------------------
This file figures out what skills a student is MISSING compared to what
companies usually want, and recommends what they should learn next.

This is a simple, rule-based system (not heavy AI) - easy to understand
and explain in interviews/viva.
"""

# This is our "industry standard" skill list - what most companies expect.
# In a real project, you could update this based on actual job postings data.
INDUSTRY_REQUIRED_SKILLS = {
    "AIDS": ["Python", "SQL", "Machine Learning", "Power BI", "Statistics", "Communication"],
    "CSE":  ["Python", "DSA", "SQL", "Java", "System Design", "Communication"],
    "IT":   ["Python", "SQL", "Cloud Basics", "Java", "Communication"],
    "ECE":  ["Embedded C", "Python", "VLSI Basics", "Communication"],
    "MECH": ["AutoCAD", "SolidWorks", "Python Basics", "Communication"],
}


def get_recommendation(student_row):
    """
    Looks at a single student's stats and gives simple text advice.
    student_row = one row from the dataframe (a dict-like object with student info)
    """
    suggestions = []

    if student_row["CGPA"] < 7.0:
        suggestions.append("Focus on improving CGPA / core subject understanding")

    if student_row["Certifications_Count"] < 2:
        suggestions.append("Complete at least 2 relevant certifications (e.g. on Coursera, NPTEL)")

    if student_row["Mock_Test_Score"] < 60:
        suggestions.append("Practice more aptitude & technical mock tests")

    if student_row["Internship_Done"] == "No":
        suggestions.append("Try to do at least one internship (even virtual/remote)")

    if student_row["Communication_Score"] < 6:
        suggestions.append("Work on communication skills - join clubs, practice mock interviews")

    if student_row["Projects_Count"] < 2:
        suggestions.append("Build at least 2-3 hands-on projects for your resume/portfolio")

    if not suggestions:
        suggestions.append("Great job! Keep maintaining your current performance.")

    return suggestions


def get_required_skills_for_department(department):
    """Returns the list of recommended skills for a given department."""
    return INDUSTRY_REQUIRED_SKILLS.get(department, ["Python", "Communication"])
