import streamlit as st
import nltk
from PyPDF2 import PdfReader
import docx
import matplotlib.pyplot as plt
from utils import *

# ---------------- SETUP ----------------
nltk.download('punkt')
nltk.download('stopwords')

st.set_page_config(page_title="Resume Analyzer Pro", layout="wide")

# ---------------- UI STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
    color: white;
}

/* Headings */
h1, h2, h3 {
    color: #00e6e6 !important;
}

/* Labels and text */
label, .stMarkdown, .stText {
    color: white !important;
    font-size: 16px;
}

/* Buttons */
.stButton>button {
    background-color: #00adb5;
    color: white;
    border-radius: 10px;
    font-size: 16px;
}

/* Input fields */
textarea {
    background-color: #1c1f26 !important;
    color: white !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🚀 Smart Resume Analyzer PRO")

# Sidebar
st.sidebar.markdown("## 📊 Dashboard")
menu = st.sidebar.selectbox("Navigation", ["Home", "Analyzer", "About"])

# ---------------- FUNCTION ----------------
def extract_text(file):
    if file.name.endswith(".pdf"):
        reader = PdfReader(file)
        return " ".join([p.extract_text() for p in reader.pages if p.extract_text()])
    else:
        doc = docx.Document(file)
        return " ".join([p.text for p in doc.paragraphs])

# ---------------- HOME ----------------
if menu == "Home":
    st.subheader("📌 AI Resume Screening Tool")
    st.write("Analyze resumes using ATS logic, Machine Learning, and NLP.")
    st.markdown("""
    ### 🔥 Features
    - 🎯 ATS Score Calculation  
    - 🧠 Skill Gap Analysis  
    - ⚠ Resume Mistake Detection  
    - 📊 Keyword Density  
    - 📖 Readability Score  
    - 💼 Experience Detection  
    """)

# ---------------- ANALYZER ----------------
elif menu == "Analyzer":

    st.subheader("📄 Resume Analyzer")

    col1, col2 = st.columns(2)

    with col1:
        file = st.file_uploader("📤 Upload Resume (PDF/DOCX)")

    with col2:
        jd = st.text_area("📋 Paste Job Description")

    if st.button("🔍 Analyze Resume"):

        if file and jd:

            resume = extract_text(file)
            clean_resume = resume.lower()
            clean_jd = jd.lower()

            # Scores
            sim = similarity_score(clean_resume, clean_jd)
            skill = skill_score(clean_resume, clean_jd)
            section = section_score(clean_resume)
            final = final_score(sim, skill, section)

            # Extra Analysis
            density = keyword_density(clean_resume, clean_jd)
            readability = readability_score(resume)
            experience = estimate_experience(resume)
            project_quality = project_analysis(clean_resume)
            issues = detect_mistakes(clean_resume)

            # ---------------- OUTPUT ----------------
            st.success(f"🎯 Final ATS Score: {final}%")

            # Chart
            fig, ax = plt.subplots()
            ax.bar(["Similarity", "Skills", "Sections"], [sim, skill, section])
            st.pyplot(fig)

            # Metrics
            col1, col2, col3 = st.columns(3)
            col1.metric("📊 Similarity", f"{round(sim,1)}%")
            col2.metric("🧠 Skills Match", f"{round(skill,1)}%")
            col3.metric("📑 Sections", f"{round(section,1)}%")

            st.markdown("---")

            # Advanced Analysis
            st.subheader("📊 Detailed Analysis")
            st.write(f"🔹 Keyword Density: {round(density,2)}%")
            st.write(f"🔹 Readability: {readability}")
            st.write(f"🔹 Experience: {experience}")
            st.write(f"🔹 Project Quality: {project_quality}")

            st.markdown("---")

            # Skills Section
            st.subheader("🧠 Skills Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.success("✔ Skills Found")
                st.write(get_skills(clean_resume))

            with col2:
                st.error("❌ Missing Skills")
                st.write(list(set(get_skills(clean_jd)) - set(get_skills(clean_resume))))

            st.markdown("---")

            # Issues Section
            st.subheader("⚠ Resume Issues")

            if issues:
                for i in issues:
                    st.warning(i)
            else:
                st.success("No major issues found!")

            st.markdown("---")

            # Suggestions
            st.subheader("💡 Suggestions")

            if final < 50:
                st.error("Improve skills, add projects, and include keywords.")
            elif final < 75:
                st.info("Enhance experience and optimize resume content.")
            else:
                st.success("Excellent ATS Resume! 🎉")

        else:
            st.error("⚠ Please upload resume and paste job description.")

# ---------------- ABOUT ----------------
elif menu == "About":
    st.markdown("""
    ## 🚀 Smart Resume Analyzer PRO

    ### 🔍 Description
    AI-powered system that evaluates resumes using ATS standards.

    ### 🧠 Tech Stack
    - Python  
    - NLP (NLTK)  
    - ML (TF-IDF + Cosine Similarity)  
    - Streamlit  

    ### 🎯 Features
    - ATS Score  
    - Skill Gap Analysis  
    - Resume Feedback  
    - Keyword Density  
    - Experience Detection  

    ### 👨‍💻 Developer
    TY BTech CSE Student
    """)