import streamlit as st
from resume_parser import extract_text
from skill_extractor import extract_skills
from llm_analyzer import analyze_resume
from recommender import recommend_jobs

st.set_page_config(page_title="LLM Resume Analyzer")

st.title("📄 LLM Resume Analyzer & Career Recommender")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    resume_text = extract_text(uploaded_file)

    st.subheader("📌 Extracted Resume Text")
    st.write(resume_text[:1000])

    skills = extract_skills(resume_text)

    st.subheader("🛠 Extracted Skills")
    st.write(skills)

    analysis = analyze_resume(resume_text)

    st.subheader("🤖 LLM Analysis")
    st.write(analysis)

    jobs = recommend_jobs(skills)

    st.subheader("💼 Recommended Job Roles")
    st.write(jobs)
