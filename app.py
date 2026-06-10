import streamlit as st
from pdf_parser import extract_text
from preprocessing import preprocess_text
from skill_extractor import extract_skills
from similarity import calculate_similarity
from ats import calculate_ats_score
from recommendations import generate_recommendations
from report_generator import create_pdf
st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.title("AI Resume Analyzer")

uploaded_resume = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if uploaded_resume and job_description:

    resume_text = extract_text(
        uploaded_resume
    )

    cleaned_resume = preprocess_text(
        resume_text
    )

    cleaned_jd = preprocess_text(
        job_description
    )

    match_score = calculate_similarity(
        cleaned_resume,
        cleaned_jd
    )

    ats_score = calculate_ats_score(
        cleaned_resume,
        cleaned_jd
    )

    skills = extract_skills(
        cleaned_resume
    )

    recommendations = (
        generate_recommendations(
            skills
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Resume Match Score",
            f"{match_score}%"
        )

    with col2:
        st.metric(
            "ATS Score",
            f"{ats_score}%"
        )

    st.subheader("Detected Skills")

    st.write(skills)

    st.subheader(
        "Recommendations"
    )

    for rec in recommendations:
        st.write("✔", rec)

    pdf_file = create_pdf(
        match_score,
        ats_score,
        skills
    )

    with open(
            pdf_file,
            "rb") as file:

        st.download_button(
            "Download Report",
            file,
            file_name="Resume_Report.pdf"
        )