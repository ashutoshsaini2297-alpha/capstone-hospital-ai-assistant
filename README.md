# Capstone: Hospital Operations Information Assistant

**Course:** Prompt Engineering, AI & ML | MBA Healthcare, Chitkara Business School | Day 6  
**Author:** Ashutosh Saini

## Objective
Demonstrate a small retrieval-grounded assistant for non-clinical hospital administration questions using synthetic policy documents.

## Run
```bash
python demo.py
```
Ask about outpatient registration hours or new appointment documents. Type `exit` to stop. The assistant retrieves from the local synthetic policy pack and should abstain when it lacks support.

## Contents
- `demo.py`: transparent keyword retrieval demonstration using Python standard library.
- `knowledge_base/`: two fictional administrative policies.
- `system_design.md`: scope, architecture, evaluation and safety.
- `test_set.csv`: answerable, unanswerable, prohibited and ambiguous test cases.

## Limitations
This is a simple teaching prototype, not production RAG, not connected to hospital systems and not clinically validated. Keyword overlap is not semantic understanding. Never use it for diagnosis, triage, treatment or patient-specific decisions.
