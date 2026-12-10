import streamlit as st
from core import DEFAULT_MODEL, extract_resume_text, tailor_resume

st.set_page_config(page_title="AI Resume Tailor", layout="wide")
st.title("AI Resume Tailor")
st.caption("Tailor any resume to a target job description using Gemini.")

with st.sidebar:
    st.header("Configuration")
    model_name = st.text_input("Gemini Model", value=DEFAULT_MODEL)
    target_role = st.text_input("Target Role (Optional)", placeholder="e.g., Software Engineer")

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("1. Resume")
    uploaded_file = st.file_uploader("Upload PDF, DOCX, or TXT", type=["pdf", "docx", "txt"])
    pasted_resume = st.text_area("Or paste resume text", height=240)

with right_col:
    st.subheader("2. Job Description")
    job_description = st.text_area("Paste the job description", height=325)

if st.button("Tailor Resume", type="primary", use_container_width=True):
    try:
        if uploaded_file is not None:
            resume_text = extract_resume_text(uploaded_file.getvalue(), uploaded_file.name)
        else:
            resume_text = pasted_resume

        with st.spinner("Tailoring your resume..."):
            tailored_output = tailor_resume(
                resume_text=resume_text,
                job_description=job_description,
                target_role=target_role,
                model_name=model_name,
            )

        st.divider()
        st.subheader("Tailored Resume")
        st.markdown(tailored_output)
        st.download_button(
            label="Download Tailored Resume (.md)",
            data=tailored_output,
            file_name="tailored_resume.md",
            mime="text/markdown",
        )
    except Exception as exc:
        st.error(str(exc))