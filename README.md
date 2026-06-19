# AI Resume Analyzer

Version 1 of a Flask application that extracts text from PDF and DOCX resumes,
then reports the document's word and character counts.

## Setup

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the application:

   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in a browser.

## Supported files

- PDF
- DOCX
- Maximum upload size: 10 MB
