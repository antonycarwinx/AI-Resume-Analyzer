import streamlit as st
import google.generativeai as genai
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")
st.title("AI Resume Analyzer")
resume_text = st.text_area("Paste your resume or skills here")
job_role = st.selectbox("Select Target Role",["Data Analyst","Data Scientist","AI Engineer","Machine Learning Engineer"])
if st.button("Analyze Resume"):
    prompt = f"""
You are a resume reviewer.

Analyze this resume for a {job_role} role.

Resume:
{resume_text}

Give only:

Strengths (3 bullet points)

Missing Skills (5 bullet points)

Suggestions (3 bullet points)

Keep the response under 150 words.
Use simple language.
"""
    response = model.generate_content(prompt)
    st.write(response.text)