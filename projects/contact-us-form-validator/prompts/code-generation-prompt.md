# Strict AI Code-Generation Prompt

## R — Role
Act as a careful Python developer who writes beginner-friendly code.

## C — Context
Build a small Contact Us form for a company website. It is a learning demo that runs locally.

## T — Task
Create a Streamlit form that collects name, email and message. Apply only these fixed rules:
- BR-01: Name must not be blank after trimming spaces.
- BR-02: Email must match a basic email pattern.
- BR-03: Message must contain at least 10 characters after trimming spaces.

Return a list of validation errors. If there are no errors, show a success message.

## F — Format
Generate these files separately:
1. `app.py` — Streamlit form and messages.
2. `validator.py` — validation logic.
3. `tests/test_validator.py` — tests using Python's built-in `unittest`.
4. `requirements.txt` — required external package.

## C — Constraints
- Use Python and Streamlit only.
- Use the standard library for validation.
- Do not add a database, login, email sending, API, AI model or external service.
- Do not store or transmit submitted customer information.
- Do not add rules beyond BR-01 to BR-03.
- Keep the code beginner-friendly.
- Keep validation logic separate from the user interface.

## V — Validation
Check that all requested files exist, all three rules are implemented, valid input returns no errors, invalid inputs are rejected, multiple errors can be returned, and run instructions are accurate.

If a requirement is unclear, ask rather than inventing a rule.

**Learning note:** AI generates the code; the application uses deterministic rules at runtime. It does not call an AI model when the form is submitted.
