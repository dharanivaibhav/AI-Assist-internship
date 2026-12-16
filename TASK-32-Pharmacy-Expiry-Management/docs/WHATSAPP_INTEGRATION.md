# Mock WhatsApp Alerts & Official Integration Guide (TASK-32)

> **Important:** This demo logs **simulated** WhatsApp alert messages inside `mock_whatsapp_alerts` in SQLite. **Real WhatsApp messages are not sent.**

## How Official WhatsApp Business Cloud API Would Connect Later
1. Create a Meta Developer app and register a WhatsApp Business Phone Number ID + permanent access token stored in `.env` (`WHATSAPP_TOKEN`, `WHATSAPP_PHONE_ID`)—never hardcoded.
2. Create approved message templates for `cold_chain_alert` and `weekly_expiry_digest`.
3. Replace the `INSERT INTO mock_whatsapp_alerts` call in `app/db.py` with an asynchronous HTTP `POST` to `https://graph.facebook.com/v20.0/{phone_id}/messages` with a timeout and retry handler.
