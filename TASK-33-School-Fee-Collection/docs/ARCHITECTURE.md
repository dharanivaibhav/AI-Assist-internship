# Technical Architecture (TASK-33)

- **Backend (`app/app.py`, `app/db.py`):** Clean Flask routes separated from SQLite parameterized queries (`?`) and validation.
- **Lightweight UI (`app/templates/`, `app/static/style.css`):** Pure server-rendered HTML5 + CSS3 designed for fast loading on basic mobile phones, plus `@media print` receipt layout.
- **Safe Payment Simulation:** Generates demonstration-only `upi://pay` strings and simulated receipts without touching real payment gateways or financial credentials.
