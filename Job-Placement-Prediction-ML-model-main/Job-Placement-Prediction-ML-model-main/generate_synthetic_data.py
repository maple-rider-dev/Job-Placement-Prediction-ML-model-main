"""Generate a reproducible synthetic CS/IT placement dataset.

This dataset is for application development and pipeline testing only. It is
not evidence of real-world hiring performance.
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
ROW_COUNT = 1200
OUTPUT_PATH = Path("data/cs_it_placement_data.csv")


DEGREES = ["BTech CSE", "BTech IT", "BTech AIML", "BCA", "MCA", "Other CS/IT"]
DSA_LEVELS = ["Beginner", "Intermediate", "Advanced"]
DOMAINS = [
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
]
INTERNSHIP_TYPES = [
    "None",
    "Virtual Internship",
    "Startup Internship",
    "Company Internship",
    "Product-Based Company Internship",
    "MAANG / Top-Tier Tech Internship",
]
GITHUB_ACTIVITY_LEVELS = ["Low", "Medium", "High"]


def bounded_normal(rng, mean, standard_deviation, minimum, maximum, size):
    return np.clip(rng.normal(mean, standard_deviation, size), minimum, maximum)


def generate_dataset(row_count=ROW_COUNT, seed=SEED):
    rng = np.random.default_rng(seed)

    cgpa = bounded_normal(rng, 7.45, 1.05, 4.5, 10.0, row_count).round(2)
    backlogs = rng.poisson(0.55, row_count).clip(0, 5)
    degree = rng.choice(DEGREES, row_count, p=[0.28, 0.20, 0.14, 0.14, 0.12, 0.12])
    dsa_level = rng.choice(DSA_LEVELS, row_count, p=[0.34, 0.46, 0.20])
    programming_languages = rng.poisson(3.0, row_count).clip(1, 8)
    leetcode_solved = rng.gamma(2.0, 55.0, row_count).clip(0, 500).round().astype(int)
    leetcode_streak = rng.gamma(2.0, 14.0, row_count).clip(0, 120).round().astype(int)
    competitive_rating = rng.normal(950, 260, row_count).clip(0, 1900).round().astype(int)
    primary_domain = rng.choice(DOMAINS, row_count)
    technical_skills_count = rng.poisson(6.0, row_count).clip(1, 18)
    projects_count = rng.poisson(3.0, row_count).clip(0, 10)
    major_projects = np.minimum(
        projects_count,
        rng.binomial(projects_count, 0.35),
    )
    deployed_projects = np.minimum(
        projects_count,
        rng.binomial(projects_count, 0.30),
    )
    github_repos = rng.poisson(7.0, row_count).clip(0, 40)
    internship_type = rng.choice(
        INTERNSHIP_TYPES,
        row_count,
        p=[0.34, 0.14, 0.16, 0.20, 0.12, 0.04],
    )
    internship_count = np.where(
        internship_type == "None",
        0,
        rng.poisson(1.15, row_count).clip(1, 4),
    )
    internship_months = np.where(
        internship_count == 0,
        0,
        (internship_count * rng.integers(2, 7, row_count)),
    )
    certifications_count = rng.poisson(2.0, row_count).clip(0, 10)
    hackathons_participated = rng.poisson(1.4, row_count).clip(0, 8)
    hackathons_won = np.minimum(
        hackathons_participated,
        rng.binomial(hackathons_participated, 0.16),
    )
    resume_score = bounded_normal(rng, 66, 15, 20, 98, row_count).round().astype(int)
    communication_score = bounded_normal(rng, 6.4, 1.65, 1, 10, row_count).round().astype(int)
    aptitude_score = bounded_normal(rng, 6.1, 1.8, 1, 10, row_count).round().astype(int)
    technical_interview_score = bounded_normal(
        rng, 6.0, 1.75, 1, 10, row_count
    ).round().astype(int)
    open_source_contributions = rng.poisson(3.0, row_count).clip(0, 30)
    github_activity = rng.choice(
        GITHUB_ACTIVITY_LEVELS,
        row_count,
        p=[0.38, 0.43, 0.19],
    )

    degree_bonus = pd.Series(degree).map(
        {
            "BTech CSE": 0.30,
            "BTech IT": 0.24,
            "BTech AIML": 0.28,
            "BCA": -0.12,
            "MCA": 0.18,
            "Other CS/IT": -0.08,
        }
    ).to_numpy()
    dsa_bonus = pd.Series(dsa_level).map(
        {"Beginner": -0.45, "Intermediate": 0.18, "Advanced": 0.65}
    ).to_numpy()
    internship_bonus = pd.Series(internship_type).map(
        {
            "None": -0.45,
            "Virtual Internship": -0.10,
            "Startup Internship": 0.20,
            "Company Internship": 0.42,
            "Product-Based Company Internship": 0.62,
            "MAANG / Top-Tier Tech Internship": 0.85,
        }
    ).to_numpy()
    github_bonus = pd.Series(github_activity).map(
        {"Low": -0.22, "Medium": 0.12, "High": 0.38}
    ).to_numpy()

    # A noisy latent score creates development data without encoding a single
    # deterministic placement rule into any one feature.
    readiness_score = (
        -5.20
        + 0.58 * (cgpa - 7.0)
        - 0.34 * backlogs
        + 0.10 * programming_languages
        + 0.0025 * leetcode_solved
        + 0.004 * leetcode_streak
        + 0.00035 * competitive_rating
        + 0.075 * technical_skills_count
        + 0.14 * projects_count
        + 0.18 * major_projects
        + 0.17 * deployed_projects
        + 0.018 * github_repos
        + 0.045 * internship_months
        + 0.08 * certifications_count
        + 0.09 * hackathons_participated
        + 0.16 * hackathons_won
        + 0.018 * (resume_score - 50)
        + 0.13 * communication_score
        + 0.12 * aptitude_score
        + 0.18 * technical_interview_score
        + 0.018 * open_source_contributions
        + degree_bonus
        + dsa_bonus
        + internship_bonus
        + github_bonus
        + rng.normal(0, 0.85, row_count)
    )
    placement_probability = 1 / (1 + np.exp(-readiness_score))
    placement_status = rng.binomial(1, placement_probability)

    return pd.DataFrame(
        {
            "cgpa": cgpa,
            "backlogs": backlogs,
            "degree": degree,
            "programming_languages": programming_languages,
            "dsa_level": dsa_level,
            "leetcode_solved": leetcode_solved,
            "leetcode_streak": leetcode_streak,
            "competitive_programming_rating": competitive_rating,
            "primary_domain": primary_domain,
            "technical_skills_count": technical_skills_count,
            "projects_count": projects_count,
            "major_projects": major_projects,
            "deployed_projects": deployed_projects,
            "github_repos": github_repos,
            "internship_type": internship_type,
            "internships_count": internship_count,
            "internship_months": internship_months,
            "certifications_count": certifications_count,
            "hackathons_participated": hackathons_participated,
            "hackathons_won": hackathons_won,
            "resume_score": resume_score,
            "communication_score": communication_score,
            "aptitude_score": aptitude_score,
            "technical_interview_score": technical_interview_score,
            "open_source_contributions": open_source_contributions,
            "github_activity": github_activity,
            "placement_status": placement_status,
        }
    )


def main():
    dataset = generate_dataset()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    dataset.to_csv(OUTPUT_PATH, index=False)
    print(f"Generated {len(dataset)} synthetic rows at {OUTPUT_PATH}")
    print(f"Placement rate: {dataset['placement_status'].mean():.1%}")


if __name__ == "__main__":
    main()
