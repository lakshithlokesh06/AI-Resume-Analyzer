import os
import re
from pathlib import Path
from uuid import uuid4

from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.exceptions import RequestEntityTooLarge
from werkzeug.utils import secure_filename

from models.resume_parser import ResumeParsingError, extract_text
from models.scorer import score_resume
from models.skill_matcher import analyze_data_analyst_match


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
ALLOWED_EXTENSIONS = {"pdf", "docx"}
MAX_UPLOAD_SIZE = 10 * 1024 * 1024

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production"),
    UPLOAD_FOLDER=str(UPLOAD_FOLDER),
    MAX_CONTENT_LENGTH=MAX_UPLOAD_SIZE,
)

UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)


def allowed_file(filename: str) -> bool:
    """Return True when the uploaded file has a supported extension."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def build_result_context(filename: str, extracted_text: str) -> dict:
    """Build the complete context required by the result template."""
    word_count = len(re.findall(r"\S+", extracted_text))

    return {
        "filename": filename,
        "word_count": word_count,
        "character_count": len(extracted_text),
        "extracted_text": extracted_text,
        "scoring": score_resume(extracted_text, word_count),
        "job_match": analyze_data_analyst_match(extracted_text),
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        flash("Please choose a resume to upload.", "danger")
        return redirect(url_for("index"))

    resume = request.files["resume"]

    if not resume.filename:
        flash("Please choose a resume to upload.", "danger")
        return redirect(url_for("index"))

    if not allowed_file(resume.filename):
        flash("Unsupported file type. Please upload a PDF or DOCX file.", "danger")
        return redirect(url_for("index"))

    original_filename = secure_filename(resume.filename)
    extension = original_filename.rsplit(".", 1)[1].lower()
    stored_filename = f"{uuid4().hex}.{extension}"
    file_path = UPLOAD_FOLDER / stored_filename

    try:
        resume.save(file_path)
        extracted_text = extract_text(file_path)

        if not extracted_text.strip():
            flash(
                "No readable text was found in this resume. "
                "Scanned PDFs may require OCR.",
                "warning",
            )
            return redirect(url_for("index"))

        result_context = build_result_context(original_filename, extracted_text)
        return render_template("result.html", **result_context)
    except ResumeParsingError as exc:
        flash(str(exc), "danger")
        return redirect(url_for("index"))
    except OSError:
        app.logger.exception("Could not process uploaded resume")
        flash("The resume could not be processed. Please try again.", "danger")
        return redirect(url_for("index"))
    finally:
        if file_path.exists():
            file_path.unlink()


@app.errorhandler(RequestEntityTooLarge)
def handle_large_upload(_error):
    flash("The selected file is too large. Maximum upload size is 10 MB.", "danger")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
