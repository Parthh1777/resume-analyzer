from flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2

app = Flask(__name__)
CORS(app)

# Simple skill database
skills_db = [
    "python", "java", "c++", "machine learning",
    "html", "css", "javascript", "react",
    "node", "sql", "data science"
]

def extract_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()

@app.route('/')
def home():
    return "Resume Analyzer API Running 🚀"

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']
    text = extract_text(file)

    found_skills = []
    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)

    score = min(len(found_skills) * 10, 100)

    # Suggestions
    missing_skills = list(set(skills_db) - set(found_skills))

    return jsonify({
        "skills": found_skills,
        "score": score,
        "suggestions": missing_skills[:5]
    })

if __name__ == '__main__':
    app.run(debug=True)