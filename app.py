import streamlit as st
from mock_candidates import candidates
from mock_jobs import jobs
from scoring import compute_match_score

# --------------- PAGE SETTINGS ----------------
st.set_page_config(page_title="Recruiter Dashboard", layout="wide")

st.title("Recruiter Discovery System – Mock Demo")
st.write("Select a job to view ranked candidates based on match score.")
st.write("---")

# --------------- JOB SELECTION ----------------
selected_job_title = st.selectbox("Select a Job Role", list(jobs.keys()))
selected_job = jobs[selected_job_title]

# --------------- JOB DESCRIPTION CARD ----------------
st.subheader("Job Description")

job_container = st.container()
with job_container:
    st.write(f"### {selected_job['title']}")
    st.write(f"**Job ID:** {selected_job['job_id']}")
    st.write(f"**Required Skills:** {', '.join(selected_job['skills_required'])}")
    st.write(f"**Preferred Skills:** {', '.join(selected_job['skills_preferred'])}")
    st.write(f"**Minimum Experience:** {selected_job['min_experience']} year(s)")
    st.write(f"**Description:** {selected_job['description']}")

st.write("---")

# --------------- MATCHING LOGIC ----------------
for c in candidates:
    c["match_score"] = compute_match_score(selected_job, c)

ranked = sorted(candidates, key=lambda x: x["match_score"], reverse=True)

# --------------- RANKED CANDIDATES ----------------
st.subheader("Ranked Candidates")

for idx, c in enumerate(ranked, start=1):

    card = st.container()
    with card:
        st.write(f"### {idx}. {c['name']} — {c['match_score']}%")
        st.write(f"**Role:** {c['role']}")
        st.write(f"**Skills:** {', '.join(c['skills'])}")
        st.write(f"**Experience:** {'; '.join(c['experience'])}")
        st.write(f"**Projects:** {', '.join(c['projects'])}")
        st.write("---")
