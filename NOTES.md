What broke: Experience range parsing selected the wrong number; city normalization and duplicate detection were case-sensitive.
Changes: Corrected minimum experience calculation, normalized city aliases, and made deduplication case-insensitive.
Backend: Added search() with city, role, fresher-only filtering, and newest-first sorting.
API: Added Flask GET /jobs endpoint with city and q query parameters.
Tests: Preserved the original tests and added search and API coverage.
Dependencies: Added Flask and pytest to requirements.txt.
Discarded: No original functionality or assignment tests were removed.
AI disclosure: Used ChatGPT for debugging, implementation guidance, test design, and documentation; reviewed and ran the changes locally.
AI prompt themes: Debug failing tests; implement search and the Flask API; review test coverage and documentation (summarized, not verbatim).
