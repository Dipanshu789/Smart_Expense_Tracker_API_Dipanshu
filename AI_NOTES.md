# AI Engineering Log

1. **AI vs Hand-written Breakdown**:
   - AI generated the initial boilerplate for the Pydantic models (`src/models.py`). This included basic `Field` usage for the OpenAPI bonus feature.
   - AI also created the first version of the `ExpenseRepository` class logic (`src/repository.py`). This logic handles list filtering and dictionary aggregations for totals and summaries.
   - The test suite (`tests/test_expenses.py`) was mostly set up by AI, but I manually edited the isolation logic. I used a fixture to inject a temporary JSON file path. This ensured that test runs did not overwrite or affect a real `expenses.json` file.
   - I crafted the `README.md` and this `AI_NOTES.md` with help from AI. This ensured that all prompt requirements and phrasing expectations were met.

2. **Validation and Changes**:
   - The AI's first draft of the `get_total` endpoint logic used the standard Python `sum()` function across all items. I confirmed that this works correctly for empty lists, which return `0`. I added a test in `test_expenses.py` to verify that total and per-category calculations are correct, even with zero expenses (they should return `0`, not an error).
   - In `routes.py`, the AI initially included business logic. It calculated the summary dictionary directly inside the `/expenses/summary` handler. I moved this to `repository.get_summary()` to maintain the necessary separation of concerns.
   - I also reviewed the 422 error outputs to ensure that Pydantic's exact validation rules (`amount > 0`, non-empty strings) triggered correctly rather than raising exceptions manually.
   - **Post-Initial Build Additions**: After further refinement, I used AI to add an `UPDATE` endpoint (`PUT /expenses/{id}`) that supports partial updates with `exclude_unset=True`. I also added custom tooltips to all Pydantic fields in `models.py` and endpoint parameters in `routes.py` to improve the OpenAPI bonus feature.

3. **Rejected Suggestions**:
   - **Suggestion**: AI recommended using `sqlite3` or an async database driver like `aiosqlite` for the repository layer instead of JSON.
   - **Reasoning**: I decided to reject this. The assignment specifically asks for an "In-memory store as the default..., with persistence to a local `expenses.json` file on every write." Adding SQLite would complicate things, violate the assignment's restrictions, and disrupt the expected simple `expenses.json` file for the grader.