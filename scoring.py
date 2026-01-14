# scoring.py

SKILL_WEIGHT = 0.5
EXPERIENCE_WEIGHT = 1.0
PROJECT_WEIGHT = 1.0

def compute_match_score(job, candidate):
    total = 0

    # Skill matches
    skill_matches = len(set(candidate["skills"]) & set(job["skills_required"]))
    total += skill_matches * SKILL_WEIGHT

    # Experience matches (semantic simulation)
    exp_text = " ".join(candidate["experience"]).lower()
    for skill in job["skills_required"]:
        if skill.lower() in exp_text:
            total += EXPERIENCE_WEIGHT

    # Project matches (semantic simulation)
    project_text = " ".join(candidate["projects"]).lower()
    for skill in job["skills_required"]:
        if skill.lower() in project_text:
            total += PROJECT_WEIGHT

    # Normalize score (arbitrary max = 10 for demonstration)
    score = min(round((total / 10) * 100), 100)

    return score
