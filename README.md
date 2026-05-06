# AI Skill Gap Analyzer

## Features

- Resume Parsing
- Skill Extraction
- Skill Gap Analysis
- ATS Score
- Ollama AI Roadmaps
- YouTube Course Recommendations
- PostgreSQL Authentication
- Analysis History

---# AI Skill Gap Analyzer

AI-powered backend system that analyzes resumes against job descriptions using NLP, embeddings, ATS scoring, and AI-generated learning roadmaps.

The system:

- Parses resumes
- Extracts technical skills
- Compares skills with job descriptions
- Detects missing skills
- Generates ATS scores
- Creates AI learning roadmaps using Ollama
- Suggests YouTube learning resources
- Stores analysis history in PostgreSQL

---

# Features

## Resume Analysis

- PDF Resume Parsing
- Skill Extraction
- Missing Skill Detection
- Semantic Similarity Matching
- ATS Compatibility Score

---

## AI Features

- Ollama Mistral AI Integration
- AI-generated Weekly Roadmaps
- Learning Recommendations
- Beginner-Friendly Project Suggestions

---

## Learning Recommendations

- YouTube v3 API Integration
- Free Course Recommendations
- Skill-based Video Suggestions

---

## Database Features

- PostgreSQL Integration
- User Authentication
- Analysis History Storage

---

# Tech Stack

## Backend

- FastAPI
- Python
- SQLAlchemy
- PostgreSQL
- psycopg2

---

## AI / NLP

- Sentence Transformers
- scikit-learn
- spaCy
- Ollama
- Mistral Model

---

## APIs

- YouTube Data API v3

---

# Project Structure

```text
skill_matching/
│
├── backend/
│   │
│   ├── app/
│   │   │
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   │
│   │   ├── routes/
│   │   │   ├── auth_routes.py
│   │   │   ├── analysis_routes.py
│   │   │   └── history_routes.py
│   │   │
│   │   ├── services/
│   │   │   ├── resume_parser.py
│   │   │   ├── skill_extractor.py
│   │   │   ├── similarity_engine.py
│   │   │   ├── ats_service.py
│   │   │   ├── youtube_service.py
│   │   │   └── ollama_service.py
│   │   │
│   │   ├── utils/
│   │   │   ├── pdf_loader.py
│   │   │   └── text_cleaner.py
│   │   │
│   │   ├── data/
│   │   │   ├── resumes/
│   │   │   │   ├── sample_resume.pdf
│   │   │   │   └── sample_resume_missing_skills.pdf
│   │   │   │
│   │   │   └── skills_db.json
│   │
│   ├── run.py
│   ├── requirements.txt
│   ├── .env
│   └── README.md
```

---

# PostgreSQL + pgAdmin Setup

## STEP 1: Install PostgreSQL

Download:

https://www.postgresql.org/download/

During installation:

- Remember your postgres password
- Keep default port = 5432
- Install pgAdmin

---

## STEP 2: Open pgAdmin

Create a database:

```text
skill_gap_db
```

---

## STEP 3: Configure .env

Create a `.env` file inside backend folder.

Example:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/skill_gap_db

YOUTUBE_API_KEY=YOUR_YOUTUBE_API_KEY

OLLAMA_MODEL=mistral

OLLAMA_URL=http://localhost:11434
```

---

# Install Ollama

Download:

https://ollama.com/download

After installation run:

```bash
ollama run mistral
```

This downloads and starts the Mistral model.

---

# Install Python Dependencies

Go inside backend folder:

```bash
cd backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# requirements.txt

```txt
fastapi
uvicorn
sqlalchemy
psycopg2-binary
python-dotenv
pydantic
passlib[bcrypt]
sentence-transformers
scikit-learn
spacy
pymupdf
python-docx
requests
ollama
numpy
pandas
```

---

# Running The Project

You need 3 terminals.

---

# Terminal 1 — Start Ollama

```bash
ollama run mistral
```

Keep this terminal running.

---

# Terminal 2 — Start FastAPI Backend

Go inside backend folder:

```bash
cd backend
```

Run:

```bash
uvicorn app.main:app --reload
```

You should see:

```bash
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

# Terminal 3 — Run Skill Gap Analyzer

Run:

```bash
python run.py
```

---

# Resume Input

When prompted:

```text
Enter Resume Path:
```

Example:

```text
backend/app/data/resumes/sample_resume.pdf
```

OR

```text
backend/app/data/resumes/sample_resume_missing_skills.pdf
```

---


# Database Tables

## users

Stores user authentication information.

## analysis_history

Stores:

- similarity score
- missing skills
- roadmap
- recommendations
- ATS scores

---


# Future Improvements

## Frontend

- React + Vite
- Tailwind CSS
- Analytics Dashboard
- Skill Charts
- Authentication UI

---

## AI Improvements

- RAG Pipeline
- LangChain
- Vector Database
- AI Interview Preparation
- GitHub Profile Analysis
- LinkedIn Parsing

# PostgreSQL + pgAdmin Setup

## STEP 1: Install PostgreSQL

Download:

https://www.postgresql.org/download/

During installation:

- Remember your postgres password
- Keep default port = 5432
- Install pgAdmin

---

## STEP 2: Open pgAdmin

Create a database:

skill_gap_db

---

## STEP 3: Configure .env

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/skill_gap_db

