**Live App:** [Open NEXUS-AI](https://nexus-ai-resume-analyzer-fjmgwh2gt2gwcf2wvp5bkh.streamlit.app/)

# 🚀 NEXUS AI – AI Resume Analyzer

An AI-powered Resume Analyzer that uses Large Language Models (LLMs) to analyze resumes, identify candidate skills, evaluate strengths and weaknesses, and provide improvement suggestions based on a given job description.

## ✨ Features

- 📄 **PDF Resume Upload** – Upload resumes in PDF format.
- 🤖 **AI-Powered Analysis** – Uses Groq API for intelligent resume analysis.
- 🎯 **Resume Match Score** – Provides an estimated match score out of 100 against a job description.
- 💡 **Skill Identification** – Extracts technical and professional skills.
- 📊 **Strengths & Weaknesses** – Identifies strong points and areas for improvement.
- 📝 **Improvement Suggestions** – Recommends ways to improve the resume.
- 🎨 **Modern UI** – Attractive blue-purple animated interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application frontend |
| Groq API | AI-powered resume analysis |
| LLM | Natural language understanding |
| PyMuPDF | PDF text extraction |
| python-dotenv | Secure environment variable management |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
NEXUS-AI-Resume-Analyzer/
│
├── app.py              # Main Streamlit application
├── pdf_reader.py       # Extracts text from PDF resumes
├── llm_analyzer.py     # AI resume analysis using Groq
├── .env                # API key configuration (not uploaded)
├── .gitignore          # Excludes private and unnecessary files
└── README.md           # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/mdyusuf007n-collab/NEXUS-AI-Resume-Analyzer.git
```

### 2. Open the project folder

```bash
cd NEXUS-AI-Resume-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install streamlit pymupdf groq python-dotenv scikit-learn pandas plotly
```

### 5. Configure the Groq API key

Create a file named `.env` in the project root directory.

Add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get an API key from [Groq Console](https://console.groq.com/keys).

**Important:** Never share your API key or upload your `.env` file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

1. User uploads a PDF resume.
2. PyMuPDF extracts the resume text.
3. User enters a job description.
4. Extracted resume content and job description are sent to the Groq-powered LLM.
5. The AI generates a structured resume analysis.
6. The application displays the analysis and estimated match score.

## 📊 Analysis Output

The application generates:

- Resume Summary
- Candidate Skills
- Education
- Experience
- Strengths
- Weaknesses
- Missing Skills
- Suggestions for Improvement
- Resume Match Score (out of 100)

*The match score is an AI-generated estimate, not a guaranteed hiring or recruitment assessment.*

## 🔐 Security

- API credentials are stored in a local `.env` file.
- `.env` and `venv/` are excluded using `.gitignore`.
- Never commit API keys or other private credentials.

## 🚀 Future Enhancements

- Job recommendation system
- ATS compatibility analysis
- Resume improvement recommendations
- Multiple resume comparison
- Downloadable AI analysis reports
- User authentication and history

## 👨‍💻 Developer

**Mohammed Yusuf N**  
B.Tech – Information Technology

## 📌 Project Repository

[GitHub – NEXUS AI Resume Analyzer](https://github.com/mdyusuf007n-collab/NEXUS-AI-Resume-Analyzer)

---

⭐ If you find this project interesting, consider giving the repository a star!
