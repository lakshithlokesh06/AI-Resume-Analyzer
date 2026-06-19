# AI Resume Analyzer for Data Analyst Roles

## Project Overview

AI Resume Analyzer for Data Analyst Roles is a Flask-based web application designed to help aspiring Data Analysts evaluate and improve their resumes. The application accepts PDF and DOCX resumes, extracts resume content, analyzes resume quality, calculates a resume score, identifies missing sections, performs skill-gap analysis, and evaluates job-match percentage against predefined Data Analyst requirements.

The project provides actionable recommendations to help users strengthen their resumes and improve their readiness for Data Analyst opportunities.

---

## Features

* Upload resumes in PDF and DOCX formats
* Automatic resume text extraction
* Resume score calculation out of 100
* Detection of missing resume sections
* Resume improvement suggestions
* Data Analyst job-match assessment
* Skill extraction from resume content
* Skill-gap analysis
* Missing skills identification
* Personalized learning recommendations
* Resume statistics (word count and character count)
* Extracted text preview

---

## Technologies Used

### Backend

* Python
* Flask

### Frontend

* HTML5
* CSS3
* Bootstrap 5

### Resume Processing

* pdfplumber
* python-docx

### Other Tools

* Jinja2
* Git

---

## Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── resume_parser.py
│   ├── scorer.py
│   └── skill_matcher.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── style.css
│
├── uploads/
│
└── SS/
```

---

## How It Works

1. User uploads a PDF or DOCX resume.
2. The system extracts text from the uploaded document.
3. Resume statistics are generated.
4. Resume sections are analyzed.
5. A resume score is calculated.
6. Skills are extracted from the resume.
7. Skills are compared against Data Analyst requirements.
8. A job-match percentage is generated.
9. Missing skills are identified.
10. Improvement recommendations are displayed.

---

## Resume Scoring Criteria

The application evaluates resumes based on:

* Contact Information
* Skills Section
* Education Section
* Experience Section
* Projects Section
* Certifications Section
* Resume Content Length

---

## Data Analyst Skill Assessment

The application compares resume skills against common Data Analyst requirements such as:

* Python
* SQL
* Excel
* Power BI
* Tableau
* Pandas
* NumPy
* Statistics
* Data Analysis
* Data Visualization

The system then calculates a job-match percentage and identifies missing skills.

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/AI-Resume-Analyzer.git
```

### Navigate to Project Directory

```bash
cd AI-Resume-Analyzer
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Mac/Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## Future Enhancements

* Support for multiple job roles
* ATS compatibility analysis
* Resume ranking system
* Resume download report
* AI-powered resume recommendations
* Database integration for resume history
* Cloud deployment support

---

## Learning Outcomes

This project demonstrates practical knowledge of:

* Flask Web Development
* Resume Parsing
* File Handling
* Python Programming
* Data Analysis Concepts
* Skill Matching Systems
* Frontend Development
* Backend Development
* Problem Solving
* Software Project Development

---

## Author

Lakshith S Lokesh

BCA (Data Analytics)

Jain Deemed-to-be University, Bengaluru
