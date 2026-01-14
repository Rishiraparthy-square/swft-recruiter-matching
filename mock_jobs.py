# mock_jobs.py

job_ml_engineer = {
    "job_id": 1,
    "title": "Machine Learning Engineer",
    "skills_required": ["Python", "TensorFlow", "Machine Learning", "NLP", "Data Pipelines"],
    "skills_preferred": ["AWS", "PyTorch", "ML Ops"],
    "min_experience": 1,
    "description": "Build and deploy ML models, work on training pipelines, and optimize inference systems."
}

job_data_scientist = {
    "job_id": 2,
    "title": "Data Scientist",
    "skills_required": ["Python", "Scikit-Learn", "Statistics", "SQL", "Data Visualization"],
    "skills_preferred": ["Tableau", "A/B Testing", "BigQuery"],
    "min_experience": 1,
    "description": "Analyze datasets, build predictive models, communicate insights, and support decision-making."
}

job_backend_engineer = {
    "job_id": 3,
    "title": "Backend Software Engineer",
    "skills_required": ["Python", "Django", "APIs", "SQL", "Distributed Systems"],
    "skills_preferred": ["Docker", "AWS", "Microservices"],
    "min_experience": 2,
    "description": "Design backend systems, develop REST APIs, manage databases, and ensure system reliability."
}

jobs = {
    "Machine Learning Engineer": job_ml_engineer,
    "Data Scientist": job_data_scientist,
    "Backend Software Engineer": job_backend_engineer,
}
