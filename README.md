# LLM Basic API

A clean, modular FastAPI backend that integrates with OpenAI's LLM API.

This project is part of my **Zero → Hero (100 Projects Journey)** to master backend systems and AI engineering.

---

##  Features

- Modular FastAPI architecture
- Clean separation of concerns (routes, services, config)
- OpenAI LLM integration
- Token usage tracking
- Estimated cost calculation
- Error handling
- Environment variable management

---

##  Architecture


app/
├── main.py → Entry point
├── routes/ → API routes
├── services/ → Business logic (LLM calls)
└── core/ → Configuration management


---

## Tech Stack

- Python 3.13
- FastAPI
- OpenAI SDK
- Uvicorn
- Python-dotenv

---

##  Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd llm_basic_api
2️. Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️. Install Dependencies
pip install fastapi uvicorn openai python-dotenv
4️. Add Environment Variables

Create .env file in root:

OPENAI_API_KEY=your_api_key_here
5️. Run Server
uvicorn app.main:app --reload

Open:
http://127.0.0.1:8000/docs

 Sample Request
POST /generate
{
  "prompt": "Explain gravity simply",
  "temperature": 0.7
}
 Sample Response
{
  "success": true,
  "response": "...",
  "tokens_used": 45,
  "estimated_cost_usd": 0.000006,
  "response_time_seconds": 1.24
}
 What I Learned

FastAPI modular architecture

Python package structure & __init__.py

Relative vs absolute imports

LLM API integration

Token usage & cost awareness

Error handling patterns

Virtual environment management

 Project Goal

This is Project #2 in my 100-project journey to become a strong Python full-stack + AI engineer.


---

Save it.

---

# 2️. Create `.gitignore`

Very important.

Create `.gitignore` in root:


venv/
pycache/
.env
*.pyc


This prevents:
- API key from being uploaded
- venv from being uploaded
- cache files

---

# 3️. Initialize Git

In project root:

```bash
git init
git add .
git commit -m "Project 2: LLM Basic API - Modular FastAPI + OpenAI Integration"