# 🤖 FUTURE_ML_03 – AI Resume Screening & Ranking System

### Future Interns Machine Learning Internship Project (FUTURE_ML_03)

An AI-powered recruitment assistant built using **Python, NLP, Machine Learning, and Streamlit** that automatically analyzes resumes, matches candidates against job descriptions, identifies skill gaps, ranks applicants, and provides recruiter insights through an interactive dashboard.

---

## 🚀 Project Overview

The AI Resume Screening & Ranking System helps recruiters automate the candidate screening process by analyzing resumes, extracting skills, comparing them against job descriptions, identifying missing skills, and ranking applicants based on their suitability.

This project demonstrates practical applications of:

- Natural Language Processing (NLP)
- Machine Learning-based similarity matching
- Resume Parsing
- Data Visualization
- Interactive Dashboard Development

---

## ✨ Features

### 📄 Resume Parsing
- Upload resumes in PDF or TXT format
- Automatic text extraction from resumes

### 🧠 Skill Extraction
- Extract technical skills from resumes
- Extract required skills from job descriptions
- NLP-based text preprocessing

### 🎯 Job Description Matching
- Compare resumes against job requirements
- Calculate candidate match scores

### 🏆 Candidate Ranking
- Rank candidates based on match percentage
- Display Top Candidate and Top 3 Candidates

### ✅ Candidate Status Classification
- Automatically classify candidates:
  - ✅ Shortlisted
  - ❌ Rejected

### 🎯 Skill Gap Analysis
- Identify missing skills
- Highlight areas requiring improvement

### 🔍 Search Candidate
- Search candidates instantly by name

### 📈 Candidate Match Progress
- Visual score progress bars
- Easy recruiter evaluation

### 📊 Analytics Dashboard
- Total resumes processed
- Shortlisted candidates
- Average match score
- Missing skills count
- Candidate distribution pie chart
- Match score analytics

### 📥 Report Generation
- Download ranking report in CSV format

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core Programming |
| Streamlit | User Interface |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Scikit-learn | Similarity Calculation |
| PyPDF2 | PDF Parsing |
| NLTK | NLP Processing |
| Matplotlib | Data Visualization |

---

## 📂 Project Structure

```text
FUTURE_ML_03/
│
├── app.py
├── skill_extractor.py
├── utils.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── resumes/
│   ├── Emily Davis.txt
│   └── Michael Brown.txt
│
└── screenshots/
    ├── Dashboard_ss.jpg
    ├── cand_ranking_ss.jpg
    ├── skill_gap_ss.jpg
    ├── analytics_ss.jpg
    └── pie_chart_ss.jpg
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone git clone https://github.com/VadaboinaSowjanya/FUTURE_ML_03.git
cd FUTURE_ML_03
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### Dashboard
![Dashboard](screenshots/Dashboard_ss.jpg)

### Candidate Ranking
![Candidate Ranking](screenshots/cand_ranking_ss.jpg)

### Skill Gap Analysis
![Skill Gap Analysis](screenshots/skill_gap_ss.jpg)

### Analytics Dashboard
![Analytics Dashboard](screenshots/analytics_ss.jpg)

### Candidate Distribution
![Candidate Distribution](screenshots/pie_chart_ss.jpg)

### Candidate Ranking
Displays ranked candidates, shortlist status, search functionality, and score progress bars.

### Analytics Dashboard
Visualizes candidate statistics and hiring insights.

---

## 🏗️ System Architecture

```text
Resume Upload (PDF/TXT)
          │
          ▼
   Resume Parsing
          │
          ▼
   Text Cleaning & NLP
          │
          ▼
   Skill Extraction
          │
          ▼
Job Description Matching
          │
          ▼
 Similarity Scoring
          │
          ▼
 Candidate Ranking
          │
          ▼
 Skill Gap Analysis
          │
          ▼
 Analytics Dashboard
```

## 🎯 Future Enhancements

- AI Resume Recommendation Engine
- Interview Readiness Prediction
- Candidate Detail Viewer
- Excel Report Export
- Advanced Skill Matching
- Resume Improvement Suggestions
- Streamlit Cloud Deployment
- Recruiter Authentication System

---

## 💡 Learning Outcomes

This project strengthened practical knowledge in:

- Natural Language Processing (NLP)
- Text Cleaning & Preprocessing
- Resume Parsing
- Similarity Score Computation
- Data Visualization
- Streamlit Application Development
- End-to-End Machine Learning Projects
- Recruiter Analytics Dashboard Design

---

## 👨‍💻 Author

### Sowjanya Vadaboina

Aspiring AI & Machine Learning Engineer passionate about building intelligent applications using Machine Learning, NLP, Data Science, and AI-powered solutions.

Future Interns – Machine Learning Internship

🔗 LinkedIn:https://www.linkedin.com/in/v-sowjanya-vadaboina-084bb1333

🔗 GitHub: https://github.com/VadaboinaSowjanya

---

⭐ If you found this project useful, consider giving the repository a star.