import unittest

from validator import validate_contact_form


class TestContactFormValidator(unittest.TestCase):
    def test_valid_submission_has_no_errors(self):
        errors = validate_contact_form(
            "Asha Patel", "asha@example.com", "I would like more information."
        )
        self.assertEqual(errors, [])

    def test_blank_name_is_rejected(self):
        errors = validate_contact_form(
            "   ", "asha@example.com", "I need some help please."
        )
        self.assertIn("Name is required.", errors)

    def test_invalid_email_is_rejected(self):
        errors = validate_contact_form(
            "Asha Patel", "not-an-email", "I need some help please."
        )
        self.assertIn(
            "Enter an email address in a basic valid format.", errors
        )

    def test_short_message_is_rejected(self):
        errors = validate_contact_form(
            "Asha Patel", "asha@example.com", "Hi"
        )
        self.assertIn(
            "Message must be at least 10 characters long.", errors
        )

    def test_multiple_invalid_fields_are_reported(self):
        errors = validate_contact_form("", "wrong", "short")
        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
