"""
generate_data.py
-----------------
This script creates SAMPLE student data (fake but realistic data)
so you can build and test the dashboard without needing real college data.

HOW TO RUN:
    python src/generate_data.py

This will create a file: data/students_data.csv
"""

import pandas as pd
import numpy as np
import os

# Make sure this script works no matter where you run it from
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "..", "data")
os.makedirs(DATA_DIR, exist_ok=True)

np.random.seed(42)  # ensures same data every time you run (for consistency)

NUM_STUDENTS = 150

departments = ["AIDS", "CSE", "ECE", "MECH", "IT"]
batches = ["2022-2026", "2023-2027"]

data = []

for i in range(1, NUM_STUDENTS + 1):
    dept = np.random.choice(departments)
    batch = np.random.choice(batches)
    cgpa = round(np.random.uniform(5.5, 9.8), 2)
    backlogs = np.random.choice([0, 0, 0, 1, 2], p=[0.5, 0.2, 0.15, 0.1, 0.05])
    certifications = np.random.randint(0, 6)          # 0 to 5 certificates
    mock_test_score = np.random.randint(30, 100)        # out of 100
    internship_done = np.random.choice(["Yes", "No"], p=[0.4, 0.6])
    internship_months = np.random.randint(1, 6) if internship_done == "Yes" else 0
    communication_score = np.random.randint(3, 10)      # out of 10
    projects_count = np.random.randint(0, 6)

    # Simple logic to decide if "Placed" - higher cgpa/score = higher chance
    placement_chance = (
        (cgpa / 10) * 0.3
        + (mock_test_score / 100) * 0.25
        + (certifications / 5) * 0.15
        + (1 if internship_done == "Yes" else 0) * 0.15
        + (communication_score / 10) * 0.15
    )
    placed = "Yes" if placement_chance > 0.55 and backlogs == 0 else \
             ("Yes" if placement_chance > 0.7 else "No")

    data.append({
        "Student_ID": f"STU{1000+i}",
        "Department": dept,
        "Batch": batch,
        "CGPA": cgpa,
        "Backlogs": backlogs,
        "Certifications_Count": certifications,
        "Mock_Test_Score": mock_test_score,
        "Internship_Done": internship_done,
        "Internship_Months": internship_months,
        "Communication_Score": communication_score,
        "Projects_Count": projects_count,
        "Placed": placed,
    })

df = pd.DataFrame(data)
output_path = os.path.join(DATA_DIR, "students_data.csv")
df.to_csv(output_path, index=False)

print(f"✅ Done! Created students_data.csv with {NUM_STUDENTS} student records.")
print(df.head())
