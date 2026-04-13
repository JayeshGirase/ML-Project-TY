import string
import re
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS_DB = [
    "python","java","c++","machine learning","deep learning",
    "nlp","data analysis","sql","tensorflow","pytorch",
    "flask","django","api","git","pandas","numpy"
]

ACTION_VERBS = [
    "developed","implemented","designed","built","created",
    "optimized","analyzed","managed","led","improved"
]

def similarity_score(resume, jd):
    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform([resume, jd])
    return cosine_similarity(vectors[0:1], vectors[1:2])[0][0] * 100

def get_skills(text):
    return [s for s in SKILLS_DB if s in text]

def skill_score(resume, jd):
    jd_skills = get_skills(jd)
    res_skills = get_skills(resume)
    if not jd_skills:
        return 0
    return (len(set(res_skills) & set(jd_skills)) / len(jd_skills)) * 100

def section_score(text):
    score = 0
    if "education" in text: score += 1
    if "experience" in text: score += 1
    if "project" in text: score += 1
    return (score / 3) * 100

def keyword_density(resume, jd):
    jd_words = jd.split()
    resume_words = resume.split()
    matched = [w for w in jd_words if w in resume_words]
    return (len(matched) / len(jd_words)) * 100 if jd_words else 0

def readability_score(text):
    words = text.split()
    sentences = text.count('.') + 1
    avg = len(words) / sentences if sentences else 0
    return "Easy" if avg < 12 else "Moderate" if avg < 20 else "Hard"

def estimate_experience(text):
    years = re.findall(r'\d+\+?\s*(?:years|yrs)', text.lower())
    return years if years else ["Not Mentioned"]

def project_analysis(text):
    if "project" not in text:
        return "No projects"
    if "github" in text:
        return "Good (with GitHub)"
    return "Average"

def detect_mistakes(text):
    issues = []
    words = text.split()
    freq = Counter(words)

    if any(c > 5 for c in freq.values()):
        issues.append("Too many repeated words")

    if len(words) < 200:
        issues.append("Resume too short")

    if not any(v in text for v in ACTION_VERBS):
        issues.append("Add strong action verbs")

    if not any(c.isdigit() for c in text):
        issues.append("Add measurable achievements")

    return issues

def final_score(sim, skill, section):
    return round((sim*0.5 + skill*0.3 + section*0.2), 2)