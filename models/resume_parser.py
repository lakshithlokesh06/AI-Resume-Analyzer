from pathlib import Path

import pdfplumber
from docx import Document


class ResumeParsingError(Exception):
    """Raised when a resume cannot be opened or parsed."""


def _extract_pdf_text(file_path: Path) -> str:
    pages = []

    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    pages.append(page_text.strip())
    except Exception as exc:
        raise ResumeParsingError(
            "The PDF could not be read. Please upload a valid, unencrypted PDF."
        ) from exc

    return "\n\n".join(pages)


def _extract_docx_text(file_path: Path) -> str:
    content = []

    try:
        document = Document(file_path)

        for paragraph in document.paragraphs:
            text = paragraph.text.strip()
            if text:
                content.append(text)

        for table in document.tables:
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if cells:
                    content.append(" | ".join(cells))
    except Exception as exc:
        raise ResumeParsingError(
            "The DOCX file could not be read. Please upload a valid Word document."
        ) from exc

    return "\n".join(content)


def extract_text(file_path: str | Path) -> str:
    """Extract and return text from a PDF or DOCX resume."""
    path = Path(file_path)

    if not path.exists():
        raise ResumeParsingError("The uploaded resume could not be found.")

    extension = path.suffix.lower()

    if extension == ".pdf":
        return _extract_pdf_text(path)
    if extension == ".docx":
        return _extract_docx_text(path)

    raise ResumeParsingError("Unsupported resume format. Use PDF or DOCX.")
