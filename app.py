from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

app = Flask(__name__)

# Small sample job database.
# Later, these can come from MySQL/SQLite.
jobs = [
    {
        "title": "Python Developer",
        "description": "Python Django SQL Git REST API software development",
        "skills": ["python", "django", "sql", "git", "rest api"]
    },
    {
        "title": "Data Analyst",
        "description": "Python SQL Pandas Excel Power BI data analysis statistics",
        "skills": ["python", "sql", "pandas", "excel", "power bi"]
    },
    {
        "title": "Machine Learning Engineer",
        "description": "Python machine learning SQL TensorFlow data science predictive models",
        "skills": ["python", "machine learning", "sql", "tensorflow"]
    },
    {
        "title": "Web Developer",
        "description": "HTML CSS JavaScript React frontend web development",
        "skills": ["html", "css", "javascript", "react"]
    }
]

all_skills = sorted(set(skill for job in jobs for skill in job["skills"]))


def clean_text(text):
    """Make text easier for NLP processing."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    return " ".join(text.split())


def find_skills(text):
    """Find known skills as whole words or phrases."""
    text = clean_text(text)
    return [
        skill for skill in all_skills
        if re.search(rf"(?<![a-z0-9+#]){re.escape(skill)}(?![a-z0-9+#])", text)
    ]


def analyze_resume(resume):
    resume_clean = clean_text(resume)
    resume_skills = find_skills(resume)
    results = []

    for job in jobs:
        job_clean = clean_text(job["description"])

        # NLP part: TF-IDF converts text into numbers.
        vectorizer = TfidfVectorizer()
        vectors = vectorizer.fit_transform([resume_clean, job_clean])

        # Cosine similarity compares the two text vectors.
        text_similarity = cosine_similarity(
            vectors[0:1], vectors[1:2]
        )[0][0]

        matched = []
        missing = []

        for skill in job["skills"]:
            if skill in resume_skills:
                matched.append(skill)
            else:
                missing.append(skill)

        skill_score = len(matched) / len(job["skills"])

        # 60% NLP similarity + 40% skill matching.
        final_score = (text_similarity * 0.60) + (skill_score * 0.40)

        results.append({
            "title": job["title"],
            "score": round(final_score * 100, 1),
            "matched": matched,
            "missing": missing
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return resume_skills, results


@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    resume_skills = []
    resume = ""

    if request.method == "POST":
        resume = request.form.get("resume", "")

        if resume.strip():
            resume_skills, results = analyze_resume(resume)

    return render_template(
        "index.html",
        results=results,
        resume_skills=resume_skills,
        resume=resume
    )


if __name__ == "__main__":
    app.run(debug=True)
