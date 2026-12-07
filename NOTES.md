# Implementation Notes

- **Issues found:** Experience ranges selected the wrong number, city aliases were case-sensitive, and duplicate detection missed case variations.
- **Fixes:** Corrected minimum experience parsing, made city normalization case-insensitive, and improved duplicate detection.
- **Search:** Added `search()` with city and role filtering, fresher-only results by default, and newest-first sorting.
- **API:** Added Flask `GET /jobs` with optional `city` and `q` query parameters.
- **Testing:** Kept the original tests unchanged and added tests for search and API behavior. All 13 tests pass.
- **Scope:** Preserved the original job data and existing functionality.
- **Limitations:** Pagination and authentication were not implemented because they were outside the requested scope.
- **AI usage:** Used ChatGPT for debugging and implementation guidance; reviewed and tested the changes locally.
