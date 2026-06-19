import re


SKILL_DATABASE = (
    "Python",
    "SQL",
    "MySQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Pandas",
    "NumPy",
    "Machine Learning",
    "Data Analysis",
    "Statistics",
    "Data Visualization",
    "Flask",
    "Git",
    "GitHub",
    "HTML",
    "CSS",
    "JavaScript",
    "Java",
    "C++",
    "Azure",
    "AWS",
    "MongoDB",
    "SQLite",
)

DATA_ANALYST_SKILLS = (
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Pandas",
    "NumPy",
    "Data Analysis",
    "Statistics",
    "Data Visualization",
)

SKILL_ALIASES = {
    "Power BI": ("power bi", "powerbi"),
    "NumPy": ("numpy",),
    "JavaScript": ("javascript", "java script"),
    "C++": ("c++", "cpp"),
    "GitHub": ("github",),
    "MySQL": ("mysql",),
    "MongoDB": ("mongodb", "mongo db"),
    "SQLite": ("sqlite",),
}


def _contains_skill(text: str, skill: str) -> bool:
    aliases = SKILL_ALIASES.get(skill, (skill.lower(),))

    return any(
        re.search(
            rf"(?<![a-z0-9]){re.escape(alias)}(?![a-z0-9])",
            text,
            re.IGNORECASE,
        )
        for alias in aliases
    )


def extract_skills(resume_text: str) -> list[str]:
    """Return known skills detected in resume text, preserving database order."""
    text = resume_text or ""
    return [skill for skill in SKILL_DATABASE if _contains_skill(text, skill)]


def _match_category(match_percentage: int) -> str:
    if match_percentage >= 90:
        return "Excellent Match"
    if match_percentage >= 75:
        return "Strong Match"
    if match_percentage >= 60:
        return "Moderate Match"
    return "Improvement Needed"


def _recommendation_for(skill: str) -> str:
    return (
        f"Learn or strengthen {skill} and demonstrate it through a practical "
        "data analysis project."
    )


def analyze_data_analyst_match(resume_text: str) -> dict:
    """Compare resume skills against the predefined Data Analyst skill profile."""
    skills_found = extract_skills(resume_text)
    found_set = set(skills_found)
    matched_skills = [
        skill for skill in DATA_ANALYST_SKILLS if skill in found_set
    ]
    missing_skills = [
        skill for skill in DATA_ANALYST_SKILLS if skill not in found_set
    ]
    match_percentage = round(
        len(matched_skills) / len(DATA_ANALYST_SKILLS) * 100
    )

    recommendations = [
        _recommendation_for(skill) for skill in missing_skills
    ]
    if not recommendations:
        recommendations.append(
            "Your resume includes all required Data Analyst skills. Add measurable "
            "project outcomes to demonstrate proficiency."
        )

    return {
        "role": "Data Analyst",
        "skills_found": skills_found,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage,
        "category": _match_category(match_percentage),
        "total_skills_detected": len(skills_found),
        "required_skill_count": len(DATA_ANALYST_SKILLS),
        "recommendations": recommendations,
    }
