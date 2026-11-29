
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional

router = APIRouter(
    prefix="/api/profile",
    tags=["Student Profile"]
)


class StudentProfile(BaseModel):
    name: str
    email: EmailStr
    department: str
    year: str
    interests: list[str] = []
    skills: list[str] = []
    career_goal: Optional[str] = None


# Temporary in-memory storage for development
profiles = {}


@router.post("/")
def create_profile(profile: StudentProfile):
    email = profile.email.lower()

    if email in profiles:
        raise HTTPException(
            status_code=409,
            detail="Profile already exists"
        )

    profiles[email] = profile.model_dump()

    return {
        "success": True,
        "message": "Student profile created successfully",
        "profile": profiles[email]
    }


@router.get("/{email}")
def get_profile(email: str):
    email = email.lower()

    if email not in profiles:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    return {
        "success": True,
        "profile": profiles[email]
    }


@router.put("/{email}")
def update_profile(email: str, profile: StudentProfile):
    email = email.lower()

    if email not in profiles:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    profiles[email] = profile.model_dump()

    return {
        "success": True,
        "message": "Student profile updated successfully",
        "profile": profiles[email]
    }
