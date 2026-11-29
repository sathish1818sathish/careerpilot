
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

router = APIRouter(
    prefix="/api/roadmap",
    tags=["Personalized Learning Roadmap"]
)


class RoadmapRequest(BaseModel):
    student_email: str
    target_career: str
    current_skills: list[str] = []
    missing_skills: list[str] = Field(min_length=1)
    weekly_hours: int = Field(default=5, ge=1, le=40)


LEARNING_RESOURCES = {
    "python": {
        "duration": "2 weeks",
        "activities": [
            "Learn Python fundamentals",
            "Practice functions and data structures",
            "Build a small Python project"
        ],
        "resource": "https://www.python.org/about/gettingstarted/"
    },
    "sql": {
        "duration": "2 weeks",
        "activities": [
            "Learn SQL queries",
            "Practice joins and subqueries",
            "Build a database project"
        ],
        "resource": "https://sqlbolt.com/"
    },
    "machine learning": {
        "duration": "4 weeks",
        "activities": [
            "Study supervised and unsupervised learning",
            "Practice model training",
            "Build a prediction model"
        ],
        "resource": "https://scikit-learn.org/stable/tutorial/"
    },
    "deep learning": {
        "duration": "4 weeks",
        "activities": [
            "Learn neural network fundamentals",
            "Study CNNs and RNNs",
            "Build a deep learning project"
        ],
        "resource": "https://www.tensorflow.org/tutorials"
    },
    "react": {
        "duration": "3 weeks",
        "activities": [
            "Learn React components and hooks",
            "Practice state management",
            "Build a React application"
        ],
        "resource": "https://react.dev/learn"
    },
    "javascript": {
        "duration": "3 weeks",
        "activities": [
            "Learn JavaScript fundamentals",
            "Practice asynchronous programming",
            "Build interactive web applications"
        ],
        "resource": "https://developer.mozilla.org/en-US/docs/Web/JavaScript"
    },
    "statistics": {
        "duration": "2 weeks",
        "activities": [
            "Learn descriptive statistics",
            "Study probability and distributions",
            "Practice statistical analysis"
        ],
        "resource": "https://www.khanacademy.org/math/statistics-probability"
    },
    "data visualization": {
        "duration": "2 weeks",
        "activities": [
            "Learn chart selection",
            "Practice visualization with Python",
            "Create an interactive dashboard"
        ],
        "resource": "https://plotly.com/python/"
    },
    "aws": {
        "duration": "3 weeks",
        "activities": [
            "Learn cloud computing fundamentals",
            "Explore core AWS services",
            "Deploy a sample application"
        ],
        "resource": "https://skillbuilder.aws/"
    },
    "linux": {
        "duration": "2 weeks",
        "activities": [
            "Learn Linux commands",
            "Practice file permissions",
            "Explore shell scripting"
        ],
        "resource": "https://ubuntu.com/tutorials"
    }
}


@router.post("/generate")
def generate_roadmap(request: RoadmapRequest):

    if not request.student_email.strip():
        raise HTTPException(
            status_code=400,
            detail="Student email is required"
        )

    roadmap = []
    total_weeks = 0

    for index, skill in enumerate(request.missing_skills):

        skill_key = skill.strip().lower()

        resource = LEARNING_RESOURCES.get(
            skill_key,
            {
                "duration": "2 weeks",
                "activities": [
                    f"Learn the fundamentals of {skill}",
                    f"Practice {skill} with exercises",
                    f"Build a practical {skill} project"
                ],
                "resource": "https://www.coursera.org/"
            }
        )

        duration_weeks = int(
            resource["duration"].split()[0]
        )

        total_weeks += duration_weeks

        roadmap.append({
            "week_order": index + 1,
            "skill": skill,
            "duration": resource["duration"],
            "activities": resource["activities"],
            "learning_resource": resource["resource"],
            "status": "Not Started"
        })

    return {
        "success": True,
        "student_email": request.student_email,
        "target_career": request.target_career,
        "weekly_hours": request.weekly_hours,
        "total_estimated_weeks": total_weeks,
        "current_skills": request.current_skills,
        "learning_roadmap": roadmap
    }


@router.get("/resources")
def get_learning_resources():

    return {
        "success": True,
        "total_resources": len(LEARNING_RESOURCES),
        "resources": LEARNING_RESOURCES
    }
