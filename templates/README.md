AI-Based Career Readiness & Skill Gap Analyzer

An NLP-based application that analyzes resumes and identifies skill gaps by comparing a candidate's existing skills with the requirements of different career roles. It helps users understand their skill strengths, identify missing skills, and explore suitable career paths.

Project Overview

The AI-Based Career Readiness & Skill Gap Analyzer is developed using Python and Flask. It processes resume content using Natural Language Processing (NLP) and compares the extracted keywords against a predefined career skills database.

The application calculates skill-matching scores for different career roles and displays matched skills, missing skills, and career recommendations.

Key Features

- Resume Input: Accepts resume content through direct text input or file uploads.
- Multiple File Formats: Supports PDF and DOCX resumes.
- NLP-Based Processing: Uses spaCy to process resume text and extract relevant keywords.
- Skill Gap Analysis: Identifies matched and missing skills for different career roles.
- Career Matching: Calculates percentage-based matching scores for each career.
- Career Ranking: Displays career options in descending order of matching scores.

Technologies Used

- Python
- Flask
- Natural Language Processing (NLP)
- spaCy
- Pandas
- PyPDF2
- python-docx
- HTML
- CSS

Project Structure

SkillGapAI/
│
├── app.py
├── skills_db.csv
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│
└── README.md

Installation and Setup

1. Clone the Repository

git clone https://github.com/swethaaviswanathan-hub/SkillGapAI.git

2. Navigate to the Project Directory

cd SkillGapAI

3. Install Required Packages

pip install flask pandas spacy PyPDF2 python-docx

4. Download the spaCy Language Model

python -m spacy download en_core_web_sm

How to Run the Application

Execute the following command in the project directory:

python app.py

Open your browser and visit:

http://127.0.0.1:5000/

How to Use

1. Open the application in your web browser.
2. Enter resume content or upload a PDF/DOCX resume.
3. Submit the resume for analysis.
4. View career-wise skill matching scores.
5. Review matched skills and identify missing skills.
6. Explore the ranked career options.

Future Enhancements

- Integration of machine-learning models for improved career recommendations.
- Expanded career roles and skill datasets.
- Personalized learning resources for identified skill gaps.
- Enhanced resume analysis and user experience.

---

Developed as a Python and NLP-based project for career readiness and skill gap analysis.
