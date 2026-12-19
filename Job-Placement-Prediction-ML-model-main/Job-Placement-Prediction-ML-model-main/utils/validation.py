"""Shared CS/IT profile schema and input validation."""

from __future__ import annotations

from typing import Any

import pandas as pd

NUMERIC_FEATURES = [
    "cgpa",
    "backlogs",
    "programming_languages",
    "leetcode_solved",
    "leetcode_streak",
    "competitive_programming_rating",
    "technical_skills_count",
    "projects_count",
    "major_projects",
    "deployed_projects",
    "github_repos",
    "internships_count",
    "internship_months",
    "certifications_count",
    "hackathons_participated",
    "hackathons_won",
    "resume_score",
    "communication_score",
    "aptitude_score",
    "technical_interview_score",
    "open_source_contributions",
]

CATEGORICAL_FEATURES = [
    "degree",
    "dsa_level",
    "primary_domain",
    "internship_type",
    "github_activity",
]

FEATURE_COLUMNS = NUMERIC_FEATURES + CATEGORICAL_FEATURES
TARGET_COLUMN = "placement_status"

CATEGORY_OPTIONS = {
    "degree": ["BTech CSE", "BTech IT", "BTech AIML", "BCA", "MCA", "Other CS/IT"],
    "dsa_level": ["Beginner", "Intermediate", "Advanced"],
    "primary_domain": [
        "Full Stack Development",
        "Frontend Development",
        "Backend Development",
        "AI / Machine Learning",
        "Data Science",
        "Data Analytics",
        "Cloud / DevOps",
        "Mobile Development",
        "Cybersecurity",
        "Other",
    ],
    "internship_type": [
        "None",
        "Virtual Internship",
        "Startup Internship",
        "Company Internship",
        "Product-Based Company Internship",
        "MAANG / Top-Tier Tech Internship",
    ],
    "github_activity": ["Low", "Medium", "High"],
}


def validate_profile(profile: dict[str, Any]) -> list[str]:
    """Return user-facing validation messages for a candidate profile."""
    errors = []

    for field in NUMERIC_FEATURES:
        value = profile.get(field)
        if value is None or not isinstance(value, (int, float)):
            errors.append(f"{field.replace('_', ' ').title()} must be numeric.")
            continue
        if value < 0:
            errors.append(f"{field.replace('_', ' ').title()} cannot be negative.")

    if profile.get("cgpa", 0) > 10:
        errors.append("CGPA must be between 0 and 10.")
    for field in ("resume_score",):
        if profile.get(field, 0) > 100:
            errors.append("Resume score must be between 0 and 100.")
    for field in ("communication_score", "aptitude_score", "technical_interview_score"):
        if not 1 <= profile.get(field, 0) <= 10:
            errors.append(f"{field.replace('_', ' ').title()} must be between 1 and 10.")

    if profile.get("major_projects", 0) > profile.get("projects_count", 0):
        errors.append("Major projects cannot exceed total projects.")
    if profile.get("deployed_projects", 0) > profile.get("projects_count", 0):
        errors.append("Deployed projects cannot exceed total projects.")
    if profile.get("hackathons_won", 0) > profile.get("hackathons_participated", 0):
        errors.append("Hackathons won/finalist cannot exceed hackathons participated.")
    if profile.get("internship_type") == "None" and profile.get("internships_count", 0) > 0:
        errors.append("Internship count must be zero when internship type is None.")
    if profile.get("internships_count", 0) == 0 and profile.get("internship_months", 0) > 0:
        errors.append("Internship duration must be zero when there are no internships.")

    for field, options in CATEGORY_OPTIONS.items():
        if profile.get(field) not in options:
            errors.append(f"{field.replace('_', ' ').title()} has an invalid selection.")

    return errors


def profile_to_frame(profile: dict[str, Any]) -> pd.DataFrame:
    """Build a one-row frame with the exact training feature order."""
    return pd.DataFrame([{field: profile[field] for field in FEATURE_COLUMNS}], columns=FEATURE_COLUMNS)
