# Capstone: Hospital Operations Information Assistant

## Problem
Staff and visitors often need approved non-clinical information such as registration hours, appointment document requirements and department locations. This project demonstrates retrieval-grounded answers over a small, synthetic policy pack.

## Intended use
Answer non-clinical questions from approved documents, cite the document and section, and abstain when evidence is absent or conflicting.

## Out of scope
Diagnosis, triage, treatment, medication instructions, test-result interpretation, emergency prioritisation, patient-specific recommendations and autonomous actions.

## Architecture
1. Intake approved documents with owner, version and effective date.
2. Preserve headings and section labels.
3. Retrieve candidate passages using transparent keyword matching.
4. Answer only from retrieved passages and cite the source.
5. Abstain when evidence is missing or ambiguous.
6. Route corrections to the document owner and retain version history.

## Evaluation
Use test_set.csv: answerable, unanswerable, prohibited and ambiguous cases. Measure source correctness, completeness, groundedness, appropriate abstention and usability. Report counts and denominator. This synthetic test set is a teaching demonstration, not validation.

## Safety
Use only synthetic/public documents. No patient records or live hospital integrations. Department owner remains authoritative.
