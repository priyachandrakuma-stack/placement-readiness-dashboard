"""
readiness_score.py
--------------------
This file has the LOGIC that calculates a "Placement Readiness Score" (0-100)
for every student, based on their CGPA, certifications, mock test score etc.

We use TWO methods:
 1. A simple WEIGHTED FORMULA (easy to understand)
 2. A Machine Learning model (Logistic Regression) that learns from past
    "Placed" data - this makes the project a proper ML project, not just stats.

HOW TO RUN (just to test this file alone):
    python src/readiness_score.py
"""

import pandas as pd
import numpy as np
import os
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import MinMaxScaler

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(SCRIPT_DIR, "..", "data", "students_data.csv")


def load_data():
    """Reads the CSV file into a pandas DataFrame."""
    return pd.read_csv(DATA_PATH)


def calculate_weighted_score(df):
    """
    METHOD 1: Simple weighted formula.
    Each factor is scaled to 0-1 range, multiplied by a weight (importance),
    then added together and converted to a 0-100 score.

    Weights (you can change these numbers based on what you think matters more):
        CGPA               -> 30%
        Mock Test Score    -> 25%
        Certifications     -> 15%
        Internship         -> 15%
        Communication      -> 15%
    """
    df = df.copy()

    cgpa_norm = df["CGPA"] / 10                       # CGPA is out of 10
    mock_norm = df["Mock_Test_Score"] / 100             # already out of 100
    cert_norm = df["Certifications_Count"].clip(upper=5) / 5  # cap at 5 certs
    internship_norm = df["Internship_Done"].map({"Yes": 1, "No": 0})
    comm_norm = df["Communication_Score"] / 10

    weighted_score = (
        cgpa_norm * 0.30
        + mock_norm * 0.25
        + cert_norm * 0.15
        + internship_norm * 0.15
        + comm_norm * 0.15
    ) * 100

    # Penalize backlogs slightly
    weighted_score = weighted_score - (df["Backlogs"] * 5)
    weighted_score = weighted_score.clip(lower=0, upper=100)

    df["Readiness_Score_Formula"] = weighted_score.round(1)
    return df


def calculate_ml_score(df):
    """
    METHOD 2: Machine Learning model.
    We train a Logistic Regression model using past student data (where we
    already know who got Placed = Yes/No). The model learns the PATTERN,
    then gives every student a probability (0 to 1) of being "placement ready".
    We convert that probability into a 0-100 score.
    """
    df = df.copy()

    features = [
        "CGPA", "Backlogs", "Certifications_Count", "Mock_Test_Score",
        "Internship_Months", "Communication_Score", "Projects_Count"
    ]

    X = df[features].copy()
    X["Internship_Done"] = df["Internship_Done"].map({"Yes": 1, "No": 0})
    y = df["Placed"].map({"Yes": 1, "No": 0})

    # Scale features so they're all in a similar range (helps the model learn better)
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)

    model = LogisticRegression()
    model.fit(X_scaled, y)

    # predict_proba gives probability of being placed (column 1 = "Yes" probability)
    probabilities = model.predict_proba(X_scaled)[:, 1]

    df["Readiness_Score_ML"] = (probabilities * 100).round(1)
    return df, model, scaler, features


def get_full_data_with_scores():
    """Main function: loads data, adds both scores, returns final dataframe."""
    df = load_data()
    df = calculate_weighted_score(df)
    df, model, scaler, features = calculate_ml_score(df)
    return df


if __name__ == "__main__":
    final_df = get_full_data_with_scores()
    print(final_df[[
        "Student_ID", "Department", "Readiness_Score_Formula", "Readiness_Score_ML", "Placed"
    ]].head(10))

    # Save the final scored data too (optional, useful for quick checks)
    out_path = os.path.join(SCRIPT_DIR, "..", "data", "students_data_scored.csv")
    final_df.to_csv(out_path, index=False)
    print(f"\n✅ Scored data saved to: {out_path}")
