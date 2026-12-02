# Recurring Payments - Prompt study using the The R-C-T-F-C-V framework

A beginner-friendly collection of practical prompts and exercises for learning prompt engineering through real-world business scenarios.

This repository focuses on using AI effectively for **Business Analysis and Product Management**—with an emphasis on clear instructions, structured outputs, validation, and avoiding unsupported assumptions.

## Example: Recurring Payments — Business Analysis

Use the prompt below to generate a structured Business Analysis document for a fintech mobile application's recurring-payments feature.

### Reusable prompt

```text
# Recurring Payments Feature — Business Analysis

## 1. ROLE
Act as a Senior Business Analyst with experience in fintech applications, digital banking and payment workflows.

Approach the task from a business requirements perspective, not a technical implementation perspective.

## 2. CONTEXT
A fintech company wants to introduce a new feature that allows customers to schedule recurring payments through its mobile application.

The following business rules have not yet been defined:
- Maximum permitted payment amount.
- Supported payment frequencies.

Other business rules may also be missing.

## 3. TASK
Prepare a structured Business Analysis document covering:
1. Functional requirements.
2. Exactly five user stories.
3. Acceptance criteria for each user story.
4. At least five negative test scenarios.
5. Clarification questions for missing business rules.

## 4. INPUTS AND ASSUMPTIONS
Use only the information provided in this prompt.

Follow these rules:
- Clearly distinguish confirmed information from missing information.
- Do not invent business rules.
- Do not assume unspecified application behaviour.
- If information is required but unavailable, mark it as TBD (To Be Decided).
- Raise clarification questions wherever business decisions are required.

## 5. OUTPUT FORMAT

# Recurring Payments Feature

## A. Functional Requirements
- Write requirements using "The system shall..." statements.
- Assign unique identifiers (FR-001, FR-002, etc.).
- Keep each requirement specific and independently understandable.
- Do not include unconfirmed business rules.

## B. User Stories
Create exactly five user stories.

Follow this format:
"As a [user], I want to [action], so that [benefit]."

Assign unique identifiers (US-001, US-002, etc.).

## C. Acceptance Criteria
Provide acceptance criteria for every user story.

Use Given-When-Then format.

Ensure each criterion is:
- Clear.
- Specific.
- Testable.
- Consistent with the confirmed requirements.

Mark unresolved behaviour as TBD rather than inventing expected outcomes.

## D. Negative Test Scenarios
Provide at least five negative test scenarios.

For each scenario include:
- Test Case ID.
- Related requirement or user story ID.
- Scenario description.
- Test steps.
- Expected result.

Include invalid inputs, missing mandatory information and unsupported values.

If the expected behaviour depends on an undefined business rule, explicitly mark it as TBD.

## E. Clarification Questions
Identify missing business rules and prepare questions for the product owner or relevant business stakeholders.

Prioritise:
- Maximum payment amount.
- Supported payment frequencies.
- Payment start date and end date.
- Ability to modify, pause or cancel a schedule.
- Handling insufficient account balance.
- Payment failure handling.
- Other relevant unresolved rules.

Do not answer these questions on behalf of the business.

## F. Requirements Traceability
Provide a simple mapping between:
- Functional requirements.
- User stories.
- Acceptance criteria.
- Negative test scenarios.

Highlight any gaps or dependencies.

## 6. CONSTRAINTS
- Do not invent or assume the maximum payment amount.
- Do not invent or assume supported payment frequencies.
- Do not invent any other unconfirmed business rules.
- Keep the scope limited to recurring payment scheduling.
- Do not include technical architecture, database design, code or UI wireframes.
- Use simple, professional business language.
- Avoid unnecessary complexity and duplication.

## 7. VALIDATION
Before finalising the document, verify:
1. All requested deliverables are included.
2. Exactly five user stories are provided.
3. Every user story has acceptance criteria.
4. All requirements have unique identifiers.
5. No unconfirmed business rule is presented as fact.
6. All unresolved rules are identified as TBD.
7. Negative test scenarios are meaningful and testable wherever the required rules are defined.
8. Requirement traceability is consistent.
9. No contradictions exist between requirements, stories and acceptance criteria.
10. The requested output structure is followed.

## 8. FINAL INSTRUCTION
Generate the complete Business Analysis document.

Where information is missing, identify it clearly and raise clarification questions instead of making assumptions.

Prioritise correctness, clarity, consistency and business applicability over the quantity of content.
```

## How to use it

1. Copy the prompt into your preferred AI assistant.
2. Review the generated requirements and test scenarios.
3. Validate all assumptions and TBD items with the relevant business stakeholders.
4. Refine the prompt for your own project and business context.

## Learning objective

Use this example to practise role-based prompting, context setting, output structuring, constraints, validation, and requirements traceability.

---

*Learning resource for educational purposes. AI-generated requirements should always be reviewed and validated before being used in a real project.*
