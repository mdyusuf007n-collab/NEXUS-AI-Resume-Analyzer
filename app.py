import streamlit as st
from pdf_reader import extract_text
from llm_analyzer import analyze_resume

st.set_page_config(
    page_title="NEXUS AI | Resume Analyzer",
    page_icon="💠",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, #18265c 0%, transparent 35%),
        radial-gradient(ellipse at 90% 20%, #401c69 0%, transparent 35%),
        #080d1c;
    color: white;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

.hero {
    padding: 38px;
    border: 1px solid rgba(132, 150, 255, 0.25);
    border-radius: 25px;
    background: linear-gradient(
        120deg,
        rgba(24, 53, 115, 0.75),
        rgba(74, 35, 123, 0.65),
        rgba(20, 40, 90, 0.75)
    );
    background-size: 200% 200%;
    animation: gradientMove 8s ease infinite;
    box-shadow: 0 15px 50px rgba(46, 65, 180, 0.15);
}

@keyframes gradientMove {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

.hero h1 {
    font-size: 43px;
    font-weight: 800;
    color: white;
    margin-bottom: 10px;
}

.hero p {
    color: #c6d1ff;
    font-size: 16px;
}

.gradient-text {
    background: linear-gradient(90deg, #55c7ff, #a78bfa, #e879f9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.feature-card {
    background: rgba(24, 36, 70, 0.65);
    border: 1px solid rgba(120, 145, 255, 0.22);
    border-radius: 18px;
    padding: 23px;
    min-height: 145px;
    transition: all 0.3s ease;
}

.feature-card:hover {
    transform: translateY(-7px);
    border-color: #9b8cff;
    box-shadow: 0 10px 35px rgba(91, 91, 255, 0.2);
}

.feature-icon {
    font-size: 29px;
}

.feature-card h3 {
    color: white;
    font-size: 17px;
}

.feature-card p {
    color: #aab8dd;
    font-size: 13px;
}

.section-title {
    color: white;
    font-size: 25px;
    font-weight: 750;
    margin-top: 30px;
    margin-bottom: 15px;
}

[data-testid="stFileUploader"] {
    background: rgba(32, 46, 88, 0.55);
    border: 1px dashed #8885ff;
    border-radius: 18px;
    padding: 18px;
}

.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 25px rgba(124, 58, 237, 0.55);
    color: white;
}

.stTextArea textarea {
    background: #111b35 !important;
    color: white !important;
    border: 1px solid #525bba !important;
    border-radius: 12px !important;
}

label, .stMarkdown p {
    color: #d5ddf8;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #8492b8;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>💠 NEXUS <span class="gradient-text">AI</span></h1>
    <h1>Resume Analyzer</h1>
    <p>
        Transform your resume into your next career opportunity.
        Analyze skills, discover gaps and improve your profile with AI.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- FEATURES ----------------

st.markdown(
    '<div class="section-title">✨ Smart Features</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📄</div>
        <h3>Resume Scanner</h3>
        <p>Extract important information from PDF resumes.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <h3>AI Intelligence</h3>
        <p>Understand your skills and professional profile.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚀</div>
        <h3>Career Growth</h3>
        <p>Discover opportunities to improve your resume.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- UPLOAD SECTION ----------------

st.markdown(
    '<div class="section-title">📤 Upload Your Resume</div>',
    unsafe_allow_html=True
)

st.write("Upload your PDF resume to begin the analysis.")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf"]
)

resume_text = ""

if uploaded_file:

    st.success("✅ Resume uploaded successfully!")
    st.write("**File:**", uploaded_file.name)

    try:
        resume_text = extract_text(uploaded_file)

        if resume_text.strip():

            st.markdown(
                '<div class="section-title">📋 Extracted Resume Content</div>',
                unsafe_allow_html=True
            )

            st.text_area(
                "Resume Information",
                resume_text,
                height=250
            )

            st.success("PDF text extraction completed!")

        else:
            st.warning(
                "No readable text found. "
                "This may be a scanned PDF."
            )

    except Exception as e:
        st.error(f"PDF processing error: {e}")


# ---------------- JOB DESCRIPTION ----------------

st.markdown(
    '<div class="section-title">🎯 Job Description</div>',
    unsafe_allow_html=True
)

job_description = st.text_area(
    "Paste the job description here",
    placeholder="Example: Python, Java, SQL, Machine Learning...",
    height=120
)


# ---------------- AI ANALYSIS ----------------

st.markdown(
    '<div class="section-title">🤖 AI Resume Analysis</div>',
    unsafe_allow_html=True
)

if st.button("🚀 Analyze My Resume", use_container_width=True):

    if not uploaded_file:
        st.warning("Please upload your PDF resume first.")

    elif not resume_text.strip():
        st.warning("No readable resume text available.")

    else:
        try:
            with st.spinner("🧠 NEXUS AI is analyzing your resume..."):

                result = analyze_resume(
                    resume_text,
                    job_description
                )

            st.success("✅ AI Analysis Completed!")

            st.markdown("### 📊 Your Resume Report")
            st.markdown(result)

        except Exception as e:
            st.error(f"AI Analysis Error: {e}")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    💠 NEXUS AI Resume Analyzer
    <br><br>
    Built with Python • Streamlit • Groq AI
    <br>
    © 2026 NEXUS AI
</div>
""", unsafe_allow_html=True)
