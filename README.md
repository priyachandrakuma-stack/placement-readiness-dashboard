# 🎓 Campus Placement Readiness Dashboard

An interactive dashboard that analyzes student data (CGPA, certifications, mock test scores, internships, communication skills) to calculate a **Placement Readiness Score** and provide personalized skill-gap recommendations.

## 📌 Problem Statement

Colleges often struggle to identify *which students need extra support* before placement season, and students themselves don't always know *what to improve*. This project solves both problems by:
- Calculating a data-driven "Placement Readiness Score" (0-100) for every student
- Comparing readiness across departments and batches
- Recommending specific skills/actions each student should focus on next

## 🚀 Features

- **Overview Dashboard** — college-wide readiness stats, score distribution, placement %
- **Individual Student Lookup** — search any student, see their score as a gauge chart + personalized recommendations
- **Department/Batch Comparison** — bar charts comparing readiness across departments and batches
- **Skill Gap Analysis** — industry-required skills vs student profile, with actionable suggestions

## 🛠️ Tech Stack

- **Python** — core programming language
- **Pandas, NumPy** — data processing
- **Scikit-learn** — Logistic Regression model to predict readiness probability
- **Streamlit** — interactive dashboard/web app
- **Plotly** — interactive charts and visualizations

## 📂 Project Structure

```
placement-readiness-dashboard/
│
├── data/
│   └── students_data.csv          # sample dataset
├── src/
│   ├── generate_data.py           # creates sample student data
│   ├── readiness_score.py         # score calculation (formula + ML model)
│   └── recommendation.py          # skill-gap recommendation logic
├── app.py                          # main Streamlit dashboard
├── requirements.txt
└── README.md
```

## ⚙️ How to Run Locally

1. Clone this repository
   ```bash
   git clone <your-repo-url>
   cd placement-readiness-dashboard
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Regenerate sample data
   ```bash
   python src/generate_data.py
   ```

4. Run the dashboard
   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in your terminal (usually `http://localhost:8501`)

## 📊 How the Readiness Score Works

Two methods are used:

1. **Weighted Formula** — CGPA (30%), Mock Test Score (25%), Certifications (15%), Internship (15%), Communication (15%), minus a penalty for backlogs.
2. **Machine Learning Model** — A Logistic Regression model trained on historical placement outcomes predicts the probability of a student being placement-ready, converted to a 0-100 score.

## 🔮 Future Scope

- Connect to real placement cell data via API/database
- Add resume parsing to auto-extract skills/certifications
- Add live job-posting scraping to keep "required skills" list updated automatically
- Deploy on Streamlit Cloud for public access

## 📸 Screenshots

*(Add your dashboard screenshots here after running the app)*

---

⭐ If you found this project useful, give it a star on GitHub!

Development Note
This project was built with AI assistance (Claude) for code structure 
and logic design. I implemented it on my system, tested it, and 
understood the underlying logic (readiness score calculation, ML model, 
and recommendation system).
