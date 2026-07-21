from flask import Flask, render_template, request
import pandas as pd
import spacy
import PyPDF2  # type: ignore
import docx    # type: ignore

nlp = spacy.load("en_core_web_sm")
app = Flask(__name__)
skills_df = pd.read_csv("skills_db.csv")

def extract_pdf_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def extract_docx_text(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text
    return text

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/analyze', methods=['POST'])
def analyze():
    resume_text = ""
    # Paste text option
    if 'resume_text' in request.form and request.form['resume_text'].strip():
        resume_text = request.form['resume_text']
    # File upload option
    elif 'resume_file' in request.files and request.files['resume_file'].filename != "":
        file = request.files['resume_file']
        if file.filename.endswith(".pdf"):
            resume_text = extract_pdf_text(file)
        elif file.filename.endswith(".docx"):
            resume_text = extract_docx_text(file)
        else:
            return "Unsupported file format"
    else:
        return "Please provide resume text or upload a file"

    doc = nlp(resume_text.lower())
    resume_words = set([token.text for token in doc if not token.is_stop and token.is_alpha])

    results = []
    for index, row in skills_df.iterrows():
        career = row['career']
        skills = set(row['skills'].lower().split())
        matched = resume_words.intersection(skills)
        missing = skills - resume_words
        score = round(len(matched)/len(skills)*100, 2)
        results.append({
            'career': career,
            'score': score,
            'matched_skills': ', '.join(matched),
            'missing_skills': ', '.join(missing)
        })

    results = sorted(results, key=lambda x: x['score'], reverse=True)
    top_career = results[0] if results else None
    return render_template("result.html", results=results, top_career=top_career)

if __name__ == "__main__":
    app.run(debug=True)