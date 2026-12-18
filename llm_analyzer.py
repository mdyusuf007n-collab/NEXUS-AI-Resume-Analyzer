import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found in .env file")

client = Groq(api_key=api_key)


def analyze_resume(resume_text, job_description=""):
    prompt = f"""
    You are an expert AI Resume Analyzer.

    Analyze the following resume.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Provide:
    1. Resume Summary
    2. Candidate Skills
    3. Education
    4. Experience
    5. Strengths
    6. Weaknesses
    7. Missing Skills
    8. Suggestions for Improvement
    9. Resume Match Score out of 100

    Give a clear and professional response.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_completion_tokens=2000
    )

    return response.choices[0].message.content