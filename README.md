# CareerMatch AI — Small Flask Project

This is a beginner-friendly AI job recommendation project.

## Folder structure

AI_Job_Recommender/
│
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css

## How the parts connect

Browser
   ↓
index.html + style.css
   ↓
Flask (app.py)
   ↓
AI functions
   ↓
TF-IDF + Cosine Similarity
   ↓
Job recommendations
   ↓
HTML displays the results

## Run in VS Code

1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:

pip install -r requirements.txt

5. Then run:

python app.py

6. Open this address in your browser:

http://127.0.0.1:5000

## Try this resume

BS Computer Science student.
Skills: Python, Java, SQL, Machine Learning, Pandas, NumPy.
Projects: Machine Learning and data analysis projects.

## What the AI does

For every job, it calculates:

1. Text similarity using TF-IDF + cosine similarity.
2. Direct skill matching.
   
4. A combined score:
   60% text similarity + 40% skill matching.

This is intentionally a small learning project. Later you can add PDF upload, a database, embeddings, user accounts, real job APIs, and deployment.
