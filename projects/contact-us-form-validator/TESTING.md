# Testing Documentation — Contact Us Form Validator

## 1. Project Overview
**Project:** Contact Us Form Validator
**Purpose:** To validate customer information submitted through a Contact Us form.

The application checks three fields:

- Name
- Email address
- Message
It displays validation errors when the submitted information does not meet the defined business rules.

## 2. Business Rules Tested

Rule ID | Business Rule | Expected Behaviour

BR-01 | Name must not be blank. | Reject blank names.

BR-02 | Email must follow a basic email format. | Reject invalid email addresses.

BR-03 | Message must contain at least 10 characters after trimming spaces. | Reject messages shorter than 10 characters.

## 3. Automated Testing
**Testing method:** Python unittest

**Command used:**

```
python -m unittest discover -s tests -v
```

### Test Results

Test Case | Description | Expected Result | Actual Result | Status

AT-01 | Valid submission | No validation errors | No errors returned | PASS

AT-02 | Blank name | Reject submission | Name validation error returned | PASS

AT-03 | Invalid email | Reject submission | Email validation error returned | PASS

AT-04 | Short message | Reject submission | Message validation error returned | PASS

AT-05 | Multiple invalid fields | Report all errors | All relevant errors returned | PASS
**Automated test summary: 5/5 passed.**

## 4. Manual Testing
**Testing method:** Direct interaction with the Streamlit application through a web browser.

### Test Results

Test Case | Input Scenario | Expected Result | Actual Result | Status

MT-01 | Invalid email address | Display email validation error | As expected | PASS

MT-02 | Blank name | Display name validation error | As expected | PASS

MT-03 | Message shorter than 10 characters | Display message validation error | As expected | PASS

MT-04 | All three fields invalid | Display all three validation errors | As expected | PASS
**Manual test summary: 4/4 passed.**

## 5. Overall Testing Summary

Testing Type | Total Tests | Passed | Failed

Automated | 5 | 5 | 0

Manual | 4 | 4 | 0

**Total** | **9** | **9** | **0**
**Overall result: PASS**

All nine executed test scenarios behaved as expected.

## 6. Testing Limitations

- Email validation checks basic formatting only. It does not verify whether an email address actually exists.
- The application does not send emails or store submitted messages.
- Testing covers the defined business rules and selected scenarios, not every possible input combination.
- The application is currently deployed locally for demonstration purposes.

## 7. Conclusion
The Contact Us Form Validator successfully passed all five automated tests and all four manual test scenarios.

The testing process confirms that the application follows its three defined business rules for the scenarios tested.
