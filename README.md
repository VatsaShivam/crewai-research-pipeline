# CrewAI Research Pipeline

Small CrewAI workflow with researcher, analyst, writer, and reviewer agents.

## Setup

```powershell
python -m venv crewai
crewai\Scripts\pip install -r requirements.txt
Copy-Item .env.example .env
```

Update `.env` with your API key.

## Run

```powershell
crewai\Scripts\python.exe main.py
```

The script stores CrewAI runtime data in a local `.crewai` directory, which is ignored by Git.
The final reviewed article is written to `outputs/final_article.md`.
