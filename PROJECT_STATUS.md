# Project status

**Stage:** Local synthetic-policy demo and automated smoke tests passed.

Completed:
- System design and scope boundaries.
- Two fictional administrative policy documents.
- Python keyword-retrieval demonstration.
- Test set covering answerable, prohibited, ambiguous and unanswerable questions.
- Automated smoke tests for registration lookup, appointment-document lookup and abstention.
- First test run exposed a false retrieval caused by generic terms; retrieval was narrowed to policy files and generic tokens were excluded.
- Follow-up GitHub Actions run passed all 3 smoke tests.

Successful verification run: https://github.com/ashutoshsaini2297-alpha/capstone-hospital-ai-assistant/actions/runs/48450247703

Limitations: keyword overlap is not semantic retrieval. The demo is not production RAG, is not connected to live hospital systems and is not clinically validated.
