import streamlit as st
from transformers import pipeline
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

# Load model only once
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="gpt2")

generator = load_model()

def generate_resume(name, education, skills, projects, experience):

    prompt = f"""
    Write a short professional summary for a resume.
    Name: {name}
    Education: {education}
    Skills: {skills}
    Projects: {projects}
    Experience: {experience} years
    """

    result = generator(prompt, max_length=150, num_return_sequences=1)
    summary = result[0]['generated_text']

    resume = f"""
    ===============================
                RESUME
    ===============================

    Name: {name}

    Education:
    {education}

    Skills:
    {skills}

    Projects:
    {projects}

    Experience:
    {experience} years

    Professional Summary:
    {summary}
    """

    return resume


def create_pdf(content):
    filename = "Generated_Resume.pdf"
    doc = SimpleDocTemplate(filename)
    elements = []
    styles = getSampleStyleSheet()

    for line in content.split("\n"):
        elements.append(Paragraph(line, styles["Normal"]))
        elements.append(Spacer(1, 0.2 * inch))

    doc.build(elements)
    return filename


# ---------------- STREAMLIT UI ----------------

st.title("🤖 AI Resume Builder")

st.write("Generate your professional resume using AI")

name = st.text_input("Enter your name")
education = st.text_input("Enter your education details")
skills = st.text_input("Enter your skills")
projects = st.text_input("Enter your projects")
experience = st.text_input("Enter your experience (years)")

if st.button("Generate Resume"):

    if name and education and skills:
        resume_content = generate_resume(name, education, skills, projects, experience)

        st.subheader("Generated Resume")
        st.text(resume_content)

        pdf_file = create_pdf(resume_content)

        with open(pdf_file, "rb") as file:
            st.download_button(
                label="Download Resume PDF",
                data=file,
                file_name="AI_Resume.pdf",
                mime="application/pdf"
            )
    else:
        st.warning("Please fill all required fields.")