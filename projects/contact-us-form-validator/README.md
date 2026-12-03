# Contact Us Form Validator

A small beginner-friendly Python web app that checks customer contact-form submissions against fixed business rules.

## What it does
- Requires a name.
- Checks a basic email format.
- Requires a message of at least 10 characters.
- Shows validation errors or a success message.

The app does not send email, save submissions, or call an AI model.

## Business rules

| ID | Rule |
|---|---|
| BR-01 | Name must not be blank. |
| BR-02 | Email must match a basic email pattern. |
| BR-03 | Message must contain at least 10 characters after trimming spaces. |

## Files
- `app.py` — Streamlit form.
- `validator.py` — deterministic validation rules.
- `tests/test_validator.py` — automated tests.
- `prompts/code-generation-prompt.md` — strict R-C-T-F-C-V prompt.
- `requirements.txt` — app dependency.

## Run locally (Windows PowerShell)

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Run automated tests:
   ```powershell
   python -m unittest discover -s tests -v
   ```
4. Start the app:
   ```powershell
   python -m streamlit run app.py
   ```
5. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## End-to-end pipeline

Business problem → fixed business rules → strict AI prompt → generated code → automated tests → GitHub checkout → local setup/build → run → manual verification.

This is a learning demo, not a production contact form.
