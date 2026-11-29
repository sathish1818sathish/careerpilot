
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

router = APIRouter(
    prefix="/api/assessment",
    tags=["Skill Assessment"]
)


class SkillAnswer(BaseModel):
    skill_name: str
    score: float = Field(ge=0, le=100)


class AssessmentRequest(BaseModel):
    student_email: str
    skills: list[SkillAnswer]


class SkillResult(BaseModel):
    skill_name: str
    score: float
    proficiency: str


# Temporary development storage
assessment_results = {}


def get_proficiency(score: float) -> str:
    if score >= 85:
        return "Expert"
    elif score >= 70:
        return "Advanced"
    elif score >= 50:
        return "Intermediate"
    elif score >= 30:
        return "Beginner"
    return "Needs Improvement"


@router.post("/submit")
def submit_assessment(request: AssessmentRequest):

    email = request.student_email.lower().strip()

    if not email:
        raise HTTPException(
            status_code=400,
            detail="Student email is required"
        )

    if not request.skills:
        raise HTTPException(
            status_code=400,
            detail="At least one skill is required"
        )

    results = []

    for skill in request.skills:

        result = SkillResult(
            skill_name=skill.skill_name,
            score=round(skill.score, 2),
            proficiency=get_proficiency(skill.score)
        )

        results.append(result.model_dump())

    assessment_results[email] = results

    average_score = round(
        sum(item["score"] for item in results) / len(results),
        2
    )

    return {
        "success": True,
        "message": "Skill assessment completed successfully",
        "student_email": email,
        "average_score": average_score,
        "total_skills": len(results),
        "results": results
    }


@router.get("/{student_email}")
def get_assessment(student_email: str):

    email = student_email.lower().strip()

    if email not in assessment_results:
        raise HTTPException(
            status_code=404,
            detail="Assessment results not found"
        )

    results = assessment_results[email]

    return {
        "success": True,
        "student_email": email,
        "results": results
    }


@router.delete("/{student_email}")
def delete_assessment(student_email: str):

    email = student_email.lower().strip()

    if email not in assessment_results:
        raise HTTPException(
            status_code=404,
            detail="Assessment results not found"
        )

    del assessment_results[email]

    return {
        "success": True,
        "message": "Assessment results deleted successfully"
    }
