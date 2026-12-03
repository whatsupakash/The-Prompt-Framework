import re


def validate_contact_form(name, email, message):
    """Return a list of validation errors for a contact form."""
    errors = []

    if not name.strip():
        errors.append("Name is required.")

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    if not re.match(email_pattern, email.strip()):
        errors.append("Enter an email address in a basic valid format.")

    if len(message.strip()) < 10:
        errors.append("Message must be at least 10 characters long.")

    return errors
