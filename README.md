# CampusConnect AI
A grounded campus FAQ assistant built with Python, Streamlit and SQLite. All sample policies are fictional. The admin interface is a local demonstration, not authenticated.

## Run on Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python seed_data.py
python -m streamlit run app.py
```
If activation is blocked, use `.\.venv\Scripts\python.exe` instead of `python` in the last three commands. On Linux/macOS activate with `source .venv/bin/activate`.

## Features
Overview, chat with approved sources, FAQ search/filter/export, admin CRUD, prompt experiments, analytics, feedback and safety tests. Mock mode needs no API. The retrieval score measures token overlap, not calibrated confidence. Each question is independent; chat history is not model context.

## Optional live model
Copy `.env.example` to `.env` and set `LLM_ENDPOINT` (full OpenAI-compatible chat completions endpoint), `LLM_API_KEY`, and `LLM_MODEL`. Enable Live model in the sidebar. The model must return the approved answer verbatim; any difference or API failure falls back to stored text. Never commit secrets. Questions and retrieved FAQ are sent to the configured provider in live mode.

## Tests
`python -m unittest discover -s tests -v`

## Git submission
```bash
git init
git add .
git commit -m "Build grounded campus FAQ assistant"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```
Create an empty GitHub repository first. The database is ignored by Git; seed_data.py recreates it. Do not upload real student information.

## Evidence
See documentation/PROJECT_REPORT.md and screenshots/README.md. Backend tests passed; browser and live endpoint have not been verified in the build environment.
