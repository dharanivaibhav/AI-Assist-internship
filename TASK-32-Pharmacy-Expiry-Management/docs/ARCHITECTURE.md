# Technical Architecture (TASK-32)

- **Backend (`app/app.py`, `app/db.py`):** Flask routes separated cleanly from SQLite queries and validation helpers.
- **Database (`SQLite`):** Four tables (`inventory`, `transfers`, `temperature_logs`, `mock_whatsapp_alerts`) with foreign-key integrity and unique `(store_name, batch_no)` constraints.
- **Frontend (`app/templates/`, `app/static/`):** Responsive sidebar layout adapting to mobile screens via media query and vanilla JS menu toggle.
