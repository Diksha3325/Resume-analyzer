def analyze_sections(resume_text):

    text = resume_text.lower()

    return {
        "contact": (
            "@" in text or
            "phone" in text or
            "mobile" in text
        ),

        "skills": "skills" in text,

        "projects": "project" in text or "projects" in text,

        "education": "education" in text,

        "experience": "experience" in text,

        "certifications": (
            "certification" in text or
            "certifications" in text
        ),

        "github": "github.com" in text,

        "linkedin": "linkedin.com" in text
    }