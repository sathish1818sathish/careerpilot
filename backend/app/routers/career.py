
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

router = APIRouter(
    prefix="/api/career",
    tags=["AI Career Discovery"]
)


class CareerRequest(BaseModel):
    student_email: str
    skills: list[str] = Field(min_length=1)
    interests: list[str] = Field(min_length=1)
    education: str
    preferred_domain: Optional[str] = None


CAREER_DATABASE = [
    {
        "title": "Data Scientist",
        "domain": "Data Science",
        "required_skills": [
            "Python", "Statistics", "Machine Learning",
            "SQL", "Data Visualization"
        ],
        "interests": ["Data Analysis", "Research", "AI"],
        "description": "Analyze complex data and build predictive models."
    },
    {
        "title": "AI/ML Engineer",
        "domain": "Artificial Intelligence",
        "required_skills": [
            "Python", "Machine Learning", "Deep Learning",
            "TensorFlow", "Mathematics"
        ],
        "interests": ["Artificial Intelligence", "Research", "Programming"],
        "description": "Develop intelligent systems and machine learning applications."
    },
    {
        "title": "Full Stack Developer",
        "domain": "Software Development",
        "required_skills": [
            "HTML", "CSS", "JavaScript", "React",
            "Node.js", "Database"
        ],
        "interests": ["Web Development", "Programming", "Design"],
        "description": "Build complete web applications and software platforms."
    },
    {
        "title": "Cybersecurity Analyst",
        "domain": "Cybersecurity",
        "required_skills": [
            "Networking", "Linux", "Python",
            "Ethical Hacking", "Security"
        ],
        "interests": ["Security", "Networking", "Problem Solving"],
        "description": "Identify vulnerabilities and protect digital systems."
    },
    {
        "title": "Cloud Engineer",
        "domain": "Cloud Computing",
        "required_skills": [
            "Linux", "Networking", "AWS",
            "Docker", "Python"
        ],
        "interests": ["Cloud Computing", "Infrastructure", "Programming"],
        "description": "Design and maintain scalable cloud infrastructure."
    },
    {
        "title": "Data Analyst",
        "domain": "Data Analytics",
        "required_skills": [
            "Python", "SQL", "Excel",
            "Statistics", "Power BI"
        ],
        "interests": ["Data Analysis", "Business", "Visualization"],
        "description": "Transform raw data into meaningful business insights."
    },
    {
        "title": "UI/UX Designer",
        "domain": "Design",
        "required_skills": [
            "Figma", "Wireframing", "Prototyping",
            "Visual Design", "User Research"
        ],
        "interests": ["Design", "Creativity", "User Experience"],
        "description": "Create intuitive and user-friendly digital experiences."
    }
]


@router.post("/discover")
def discover_careers(request: CareerRequest):

    student_skills = {
        skill.strip().lower()
        for skill in request.skills
    }

    student_interests = {
        interest.strip().lower()
        for interest in request.interests
    }

    recommendations = []

    for career in CAREER_DATABASE:

        required_skills = {
            skill.lower()
            for skill in career["required_skills"]
        }

        career_interests = {
            interest.lower()
            for interest in career["interests"]
        }

        matched_skills = student_skills.intersection(required_skills)
        matched_interests = student_interests.intersection(career_interests)

        skill_score = (
            len(matched_skills) / len(required_skills)
        ) * 70

        interest_score = (
            len(matched_interests) / len(career_interests)
        ) * 30

        match_score = round(skill_score + interest_score, 2)

        recommendations.append({
            "career_title": career["title"],
            "domain": career["domain"],
            "match_score": match_score,
            "matched_skills": sorted(matched_skills),
            "missing_skills": sorted(required_skills - student_skills),
            "description": career["description"]
        })

    if request.preferred_domain:
        matching_domain = [
            career for career in recommendations
            if career["domain"].lower() == request.preferred_domain.lower()
        ]

        if matching_domain:
            recommendations = matching_domain

    recommendations.sort(
        key=lambda career: career["match_score"],
        reverse=True
    )

    return {
        "success": True,
        "student_email": request.student_email,
        "message": "Career recommendations generated successfully",
        "recommendations": recommendations[:5]
    }


@router.get("/roles")
def get_career_roles():

    return {
        "success": True,
        "total_roles": len(CAREER_DATABASE),
        "careers": CAREER_DATABASE
    }
