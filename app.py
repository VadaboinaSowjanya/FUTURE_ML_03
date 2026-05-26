from utils import (
    extract_text_from_pdf,
     extract_text_from_txt,
    clean_text,
    calculate_similarity
)

from skill_extractor import (
    extract_skills,
    find_missing_skills
)

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<style>

/* -----------------------------
GENERAL
------------------------------*/

html, body, [class*="css"]{
    font-family:'Poppins',sans-serif;
}

.stApp{
    background:#f6f8fc;
}


/* -----------------------------
SIDEBAR
------------------------------*/

section[data-testid="stSidebar"]{
    background: linear-gradient(
        180deg,
        #2563eb,
        #1e3a8a
    );
}

section[data-testid="stSidebar"] *{
    color:white;
}

section[data-testid="stSidebar"] label{
    font-weight:600;
}


/* -----------------------------
HEADINGS
------------------------------*/

h1{
    color:#1e293b;
    font-weight:700;
}

h2{
    color:#1e293b;
    font-weight:700;
}

h3{
    color:#334155;
    font-weight:600;
}


/* -----------------------------
METRIC CARDS
------------------------------*/

[data-testid="metric-container"]{

    background:white;

    border-radius:16px;

    padding:15px;

    box-shadow:
    0 4px 20px
    rgba(0,0,0,0.06);

    border-left:
    5px solid #2563eb;
}


/* -----------------------------
TABLES
------------------------------*/

[data-testid="stDataFrame"]{

    border-radius:16px;

    overflow:hidden;

    box-shadow:
    0 4px 20px
    rgba(0,0,0,0.06);
}


/* -----------------------------
SUCCESS BOXES
------------------------------*/

.stSuccess{

    border-radius:12px;

    border-left:
    6px solid #10b981;
}


/* -----------------------------
BUTTONS
------------------------------*/

.stButton > button{

    background:#2563eb;

    color:white;

    border:none;

    border-radius:10px;

    padding:10px 25px;

    font-weight:600;
}

.stButton > button:hover{

    background:#1d4ed8;

    transform:scale(1.02);
}


/* -----------------------------
DOWNLOAD BUTTON
------------------------------*/

.stDownloadButton > button{

    background:#10b981;

    color:white;

    border:none;

    border-radius:10px;

    font-weight:600;
}

.stDownloadButton > button:hover{

    background:#059669;
}


/* -----------------------------
TEXT INPUT
------------------------------*/

.stTextInput input{

    border-radius:10px;
}

textarea{

    border-radius:10px !important;
}


/* -----------------------------
FILE UPLOADER
------------------------------*/

[data-testid="stFileUploader"]{

    border-radius:15px;
}


/* -----------------------------
PROGRESS BARS
------------------------------*/

.stProgress > div > div{

    background-color:#2563eb;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("📄 Resume Screening System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Upload Resumes",
        "Candidate Ranking",
        "Skill Gap Analysis",
        "Analytics"
    ]
)

# =====================================================
# DASHBOARD
# =====================================================
if page == "Dashboard":

    st.markdown("""
<div style='
background:linear-gradient(
135deg,
#2563eb 0%,
#3b82f6 40%,
#4f46e5 100%
);
padding:30px;
border-radius:20px;
color:white;
margin-bottom:25px;
box-shadow:0 10px 30px rgba(37,99,235,0.25);
backdrop-filter:blur(8px);
'>

<h1 style='
margin:0;
font-size:56px;
font-weight:800;
font-family:Poppins,sans-serif;
line-height:1.15;
color:white;
letter-spacing:-1px;
text-shadow:
0px 2px 10px rgba(255,255,255,0.25);
'>
🤖 AI Resume Screening &
<br>
Ranking System
</h1>
                
<p style='
font-size:20px;
font-weight:400;
opacity:0.95;
margin-top:15px;
line-height:1.7;
color:#f8fafc;
'>
Automatically analyze resumes, evaluate candidate-job fit,
identify skill gaps, and rank applicants using AI-powered screening.
</p>

</div>
""", unsafe_allow_html=True)
    if "results_df" in st.session_state:

        results_df = st.session_state["results_df"]

        total_resumes = len(results_df)

        shortlisted = len(
            results_df[
                results_df["Match Score"] >= 40
            ]
        )

        avg_match = results_df["Match Score"].mean()

        missing_count = (
            results_df["Missing Skills"]
            .astype(str)
            .apply(lambda x: x != "")
            .sum()
        )

    else:

        total_resumes = 0
        shortlisted = 0
        avg_match = 0
        missing_count = 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(" 📄 Total Resumes", total_resumes)

    with col2:
        st.metric(" ✅ Shortlisted", shortlisted)

    with col3:
        st.metric(
            " 📊 Average Match",
            f"{avg_match:.2f}%"
        )

    with col4:
        st.metric(" ⚠ Missing Skills",
            missing_count
        )

    if "results_df" in st.session_state:

        top_candidate = (
            st.session_state["results_df"]
            .iloc[0]["Candidate"]
        )

        st.markdown(f"""
<div style="
background:#ecfdf5;
padding:18px;
border-radius:15px;
border-left:6px solid #10b981;
font-size:20px;
font-weight:600;
box-shadow:0px 4px 12px rgba(0,0,0,0.08);
">

🏆 Top Candidate:
<b>{top_candidate}</b>

</div>
""",
unsafe_allow_html=True)

    st.divider()

    st.subheader("System Features")

    st.markdown("""
    ✅ Resume Parsing

    ✅ Skill Extraction using NLP

    ✅ Job Description Matching

    ✅ Candidate Ranking

    ✅ Skill Gap Detection

    ✅ Recruiter Analytics Dashboard
    """)
# =====================================================
# UPLOAD RESUMES
# =====================================================
elif page == "Upload Resumes":

    st.title("📤 Upload Resumes")

    uploaded_files = st.file_uploader(
        "Upload Candidate Resumes",
        type=["pdf", "txt"],
        accept_multiple_files=True
    )

    st.subheader("Job Description")

    jd_file = st.file_uploader(
       "Upload JD File (PDF/TXT)",
        type=["pdf", "txt"]
  )

    jd = st.text_area(
       "Or Paste Job Description",
        height=250
    )
    if jd_file:

        if jd_file.name.endswith(".pdf"):
            jd = extract_text_from_pdf(jd_file)

        elif jd_file.name.endswith(".txt"):
            jd = extract_text_from_txt(jd_file)

        jd = clean_text(jd)

    if st.button("Analyze Candidates"):

       if uploaded_files and len(jd.strip()) > 0:

            results = []

            for file in uploaded_files:

                if file.name.endswith(".pdf"):
                    resume_text = extract_text_from_pdf(file)

                elif file.name.endswith(".txt"):
                     resume_text = extract_text_from_txt(file)
                resume_text = clean_text(resume_text)
            

                score = calculate_similarity(
                    resume_text,
                    jd
                )

                resume_skills = extract_skills(
                    resume_text
                )

                jd_skills = extract_skills(
                    jd
                )

                missing_skills = find_missing_skills(
                    resume_skills,
                    jd_skills
                )

                results.append({
                    "Candidate": file.name,
                    "Match Score": round(score, 2),
                    "Skills": ", ".join(resume_skills),
                    "Missing Skills": ", ".join(missing_skills)
                })

            results_df = pd.DataFrame(results)

            results_df = results_df.sort_values(
                by="Match Score",
                ascending=False
            )
            results_df = results_df.reset_index(drop=True)
            results_df.insert(
                0,
               "Rank",
                range(1, len(results_df) + 1)
            ) 
            results_df["Status"] = results_df["Match Score"].apply(
                   lambda x:
                   "✅ Shortlisted"
                    if x >= 40
                     else "❌ Rejected"
                )
     

            
            st.session_state["results_df"] = results_df

            st.success(
                "Analysis Completed Successfully"
            )



            st.subheader(
                "Candidate Ranking"
            )

            st.dataframe(
                results_df[
                   [
                        "Rank",
                       "Candidate",
                       "Match Score",
                        "Status"
                    ]
                 ],
                 use_container_width=True
             )
       else:

            st.warning(
                "Please upload resumes and paste a job description."
            )

# =====================================================
# CANDIDATE RANKING
# =====================================================
elif page == "Candidate Ranking":

    st.title("🏆 Candidate Ranking")

    if "results_df" in st.session_state:

        results_df = st.session_state["results_df"]

        # Top Candidate Card
        top_candidate = (
            results_df.iloc[0]["Candidate"]
            .replace(".pdf", "")
            .replace(".txt", "")
        )

        st.markdown(f"""
        <div style="
        background:#ecfdf5;
        padding:18px;
        border-radius:15px;
        border-left:6px solid #10b981;
        font-size:22px;
        font-weight:600;
        margin-bottom:20px;
        ">
        🏆 Top Candidate:
        <b>{top_candidate}</b>
        </div>
        """,
        unsafe_allow_html=True)

        # Top 3 Candidates
        st.subheader("🥇 Top Candidates")

        for _, row in results_df.head(3).iterrows():

            candidate_name = (
                row["Candidate"]
                .replace(".pdf", "")
                .replace(".txt", "")
            )

            medal = (
                "🥇" if row["Rank"] == 1
                else "🥈" if row["Rank"] == 2
                else "🥉"
            )

            st.info(
                f"{medal} Rank {row['Rank']} | "
                f"{candidate_name} | "
                f"{row['Match Score']:.2f}%"
            )

        # Table Data
        display_df = results_df[
            [
                "Rank",
                "Candidate",
                "Match Score",
                "Status",
                "Missing Skills"
            ]
        ].reset_index(drop=True)

        display_df["Candidate"] = (
            display_df["Candidate"]
            .str.replace(".pdf", "", regex=False)
            .str.replace(".txt", "", regex=False)
        )

        # Search Box
        search_candidate = st.text_input(
            "",
            placeholder="🔍 Search candidate by name..."
        )

        if search_candidate:

            display_df = display_df[
                display_df["Candidate"].str.contains(
                    search_candidate,
                    case=False,
                    na=False
                )
            ]

        # Ranking Table
        st.subheader("📋 Candidate Ranking Table")

        st.dataframe(
            display_df,
            use_container_width=True
        )

        # CSV Download
        csv = display_df.to_csv(index=False)

        st.download_button(
            "📥 Download Ranking Report",
            csv,
            file_name="candidate_ranking.csv",
            mime="text/csv"
        )

        # Progress Bars
        st.subheader("📈 Candidate Match Scores")

        for _, row in results_df.iterrows():

            candidate_name = (
                row["Candidate"]
                .replace(".pdf", "")
                .replace(".txt", "")
            )

            st.write(
                f"**{candidate_name}**"
            )

            st.progress(
                min(int(row["Match Score"]), 100)
            )

            st.write(
                f"{row['Match Score']:.2f}%"
            )

    else:

        st.warning(
            "Please analyze resumes first."
        )
# =====================================================
# SKILL GAP ANALYSIS
# =====================================================
elif page == "Skill Gap Analysis":

    st.title("🎯 Skill Gap Analysis")

    if "results_df" in st.session_state:

        results_df = st.session_state["results_df"]

        for _, row in results_df.iterrows():

            st.subheader(
                row["Candidate"]
            )

            st.write(
                f"Match Score: {row['Match Score']:.2f}%"
            )

            if row["Missing Skills"] == "":

                st.success(
                    "No major skill gaps detected"
                )

            else:

                st.write(
                    f"Missing Skills: {row['Missing Skills']}"
                )

            st.divider()

    else:

        st.warning(
            "Please analyze resumes first."
        )

# =====================================================
# ANALYTICS
# =====================================================
elif page == "Analytics":

    st.title("📊 Analytics Dashboard")

    if "results_df" in st.session_state:

        results_df = st.session_state["results_df"]

        total_resumes = len(results_df)

        shortlisted = len(
            results_df[
                results_df["Match Score"] >= 40
            ]
        )

        avg_match = results_df["Match Score"].mean()

        missing_count = (
            results_df["Missing Skills"]
            .astype(str)
            .apply(lambda x: x != "")
            .sum()
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Resumes",
            total_resumes
        )

        col2.metric(
            "Shortlisted",
            shortlisted
        )

        col3.metric(
            "Average Match",
            f"{avg_match:.2f}%"
        )

        col4.metric(
            "Missing Skills",
            missing_count
        )

        st.subheader(
            "Candidate Match Scores"
        )

        fig, ax = plt.subplots()

        ax.bar(
            results_df["Candidate"],
            results_df["Match Score"]
        )

        ax.set_ylabel(
            "Match Score"
        )

        plt.xticks(
            rotation=45,
            ha="right"
        )

        st.pyplot(fig)
        shortlisted = len(
           results_df[results_df["Match Score"] >= 40]
   )

        rejected = len(results_df) - shortlisted

        fig2, ax2 = plt.subplots()

        ax2.pie(
             [shortlisted, rejected],
             labels=["Shortlisted", "Rejected"],
            autopct="%1.1f%%"
        )

        ax2.set_title("Candidate Distribution")

        st.pyplot(fig2)

        st.subheader(
            "Recruiter Insights"
        )

        st.write(
            f"🏆 Top Candidate: {results_df.iloc[0]['Candidate']}"
        )

        st.write(
            f"📈 Average Match Score: {avg_match:.2f}%"
        )

        st.write(
            f"✅ Shortlisted Candidates: {shortlisted}"
        )

    else:

        st.warning(
            "Please analyze resumes first."
        )