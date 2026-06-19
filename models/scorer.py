import re
from dataclasses import asdict, dataclass


EMAIL_PATTERN = re.compile(
    r"\b[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}\b",
    re.IGNORECASE,
)
PHONE_PATTERN = re.compile(
    r"(?<!\w)\+?\d[\d \t().\-]{8,}\d(?!\w)"
)
LINK_PATTERN = re.compile(
    r"(?:https?://|www\.)\S+|(?:linkedin\.com/in/|github\.com/)\S+",
    re.IGNORECASE,
)

SECTION_RULES = {
    "Skills": {
        "points": 15,
        "keywords": {
            "skills",
            "technical skills",
            "core skills",
            "key skills",
            "competencies",
            "core competencies",
            "technologies",
            "tools and technologies",
            "technical proficiencies",
        },
    },
    "Education": {
        "points": 15,
        "keywords": {
            "education",
            "academic background",
            "academic qualifications",
            "educational background",
            "qualifications",
        },
    },
    "Experience": {
        "points": 20,
        "keywords": {
            "experience",
            "work experience",
            "professional experience",
            "employment history",
            "work history",
            "career history",
            "professional background",
        },
    },
    "Projects": {
        "points": 15,
        "keywords": {
            "projects",
            "project experience",
            "personal projects",
            "academic projects",
            "selected projects",
            "key projects",
        },
    },
    "Certifications": {
        "points": 10,
        "keywords": {
            "certifications",
            "certificates",
            "licenses and certifications",
            "certifications and licenses",
            "professional certifications",
        },
    },
}

SECTION_SUGGESTIONS = {
    "Skills": "Add a dedicated skills section with role-relevant tools and technologies.",
    "Education": "Add an education section with your degree, institution, and graduation details.",
    "Experience": "Add a professional experience section with measurable achievements.",
    "Projects": "Showcase relevant projects and describe the impact, technologies, and outcomes.",
    "Certifications": "List relevant certifications, licenses, or completed professional training.",
}


@dataclass(frozen=True)
class ResumeScore:
    score: int
    category: str
    missing_sections: list[str]
    suggestions: list[str]
    detected_sections: list[str]
    contact_details: dict[str, bool]
    word_count: int

    def to_dict(self) -> dict:
        return asdict(self)


def _normalize_heading(line: str) -> str:
    heading = line.strip().lower()
    heading = re.sub(r"^[\s\-–—•|:]+|[\s\-–—•|:]+$", "", heading)
    heading = re.sub(r"[^a-z0-9&+ ]", " ", heading)
    heading = re.sub(r"\s+", " ", heading)
    return heading.strip()


def _looks_like_heading(line: str, keywords: set[str]) -> bool:
    normalized = _normalize_heading(line)

    if not normalized or len(normalized.split()) > 6:
        return False

    return normalized in keywords or any(
        normalized.startswith(f"{keyword} ") and len(normalized.split()) <= 4
        for keyword in keywords
    )


def _detect_sections(text: str) -> dict[str, bool]:
    lines = [line for line in text.splitlines() if line.strip()]

    return {
        section: any(
            _looks_like_heading(line, rule["keywords"])
            for line in lines
        )
        for section, rule in SECTION_RULES.items()
    }


def _has_phone_number(text: str) -> bool:
    for match in PHONE_PATTERN.finditer(text):
        digits = re.sub(r"\D", "", match.group())
        if 10 <= len(digits) <= 15:
            return True
    return False


def _score_category(score: int) -> str:
    if score >= 90:
        return "Excellent"
    if score >= 75:
        return "Good"
    if score >= 60:
        return "Average"
    return "Needs Improvement"


def score_resume(text: str, word_count: int | None = None) -> dict:
    """Score resume content against the application's 100-point rubric."""
    cleaned_text = text or ""
    total_words = (
        word_count
        if word_count is not None
        else len(re.findall(r"\S+", cleaned_text))
    )

    contact_details = {
        "email": bool(EMAIL_PATTERN.search(cleaned_text)),
        "phone": _has_phone_number(cleaned_text),
        "link": bool(LINK_PATTERN.search(cleaned_text)),
    }
    detected = _detect_sections(cleaned_text)

    score = sum(5 for is_present in contact_details.values() if is_present)
    score += sum(
        SECTION_RULES[section]["points"]
        for section, is_present in detected.items()
        if is_present
    )
    if total_words > 300:
        score += 10

    missing_sections = [
        section for section, is_present in detected.items() if not is_present
    ]
    suggestions = [
        SECTION_SUGGESTIONS[section] for section in missing_sections
    ]

    if not contact_details["email"]:
        suggestions.append("Add a professional email address to your contact information.")
    if not contact_details["phone"]:
        suggestions.append("Add a current phone number so recruiters can reach you.")
    if not contact_details["link"]:
        suggestions.append(
            "Add a LinkedIn profile or portfolio link to strengthen your professional presence."
        )
    if total_words <= 300:
        suggestions.append(
            "Expand your resume beyond 300 words with concise, achievement-focused details."
        )
    if not suggestions:
        suggestions.append(
            "Your resume covers the core scoring criteria. Keep tailoring it to each job description."
        )

    result = ResumeScore(
        score=min(score, 100),
        category=_score_category(score),
        missing_sections=missing_sections,
        suggestions=suggestions,
        detected_sections=[
            section for section, is_present in detected.items() if is_present
        ],
        contact_details=contact_details,
        word_count=total_words,
    )
    return result.to_dict()
