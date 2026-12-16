# Technical Architecture (TASK-35)

- **Backend (`app/app.py`, `app/db.py`):** Separates Flask HTTP routes and `secure_filename` image upload handling from SQLite parameterized queries (`?`) and aggregation logic.
- **Database (`SQLite`):** `dealers` (1:N) `warranty_claims` with unique `dealer_code` and `serial_number`.
- **Upload Safety:** Validates allowed extensions (`.png`, `.jpg`, `.jpeg`, `.webp`) and sanitizes filenames via `werkzeug.utils.secure_filename`.
