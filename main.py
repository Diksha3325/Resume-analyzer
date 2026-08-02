from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from utils import extract_text
from nlp_engine import extract_skills
from section_analyzer import analyze_sections

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend Working"}

@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    # Resume Text
    resume_text = extract_text(file.file).lower()
    
    sections = analyze_sections(resume_text)

    jd_text = job_description.lower()

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)


    # Compare with Resume
    matched_skills = list(set(resume_skills) & set(jd_skills))
    missing_skills = list(set(jd_skills) - set(resume_skills))

    recommended_skills = missing_skills[:5]

    # ATS Score 
    score = 0
    if len(jd_skills) > 0:
        score += (len(matched_skills) / len(jd_skills)) * 40

    # Resume Sections
    if sections["projects"]:
        score += 20

    if sections["experience"]:
        score += 10

    if sections["education"]:
        score += 10

    if sections["github"]:
        score += 10

    if sections["linkedin"]:
        score += 5

    if sections["certifications"]:
        score += 5
    
    score = round(score)

    # Suggestions
    suggestions = []
    
    if len(missing_skills) > 0:
        top_skills = ", ".join(missing_skills[:3])
        suggestions.append(
            f"Your resume is missing important skills like {top_skills}. Add them only if you have practical experience."
        )

    if not sections["projects"]:
        suggestions.append(
            "Add at least 2 strong projects with measurable outcomes."
        )

    if not sections["github"]:
        suggestions.append(
           "Include your GitHub profile to showcase your work."
        )

    if not sections["linkedin"]:
        suggestions.append(
            "Add your LinkedIn profile for better professional visibility."
        )

    if not sections["certifications"]:
        suggestions.append(
            "Relevant certifications can strengthen your resume."
        )

    if score >= 80:
        suggestions.append(
            "Your resume is a strong match for this job."
        )

    return { 
        "file_name": file.filename,
        "ats_score": score, 
        "recommended_skills": recommended_skills,
        "missing_skills":missing_skills,
        "suggestions": suggestions,
        "sections": sections
    }    

    
    
    

   