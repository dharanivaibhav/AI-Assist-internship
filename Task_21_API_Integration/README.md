# Task 21: API Integration — Weather Information App

A responsive Flask web application that looks up live city weather using the public Open-Meteo Geocoding and Forecast APIs with timeouts, bounded retries, and mocked unit tests.

---

## Project Objectives
- Integrate a real public REST API (**Open-Meteo**, requiring **no secret API key**) in a clean Python + Flask backend.
- Handle invalid user inputs, network failures, timeouts, and unexpected API payloads gracefully.
- Retry only **transient** network or `5xx`/`429` errors—never permanent errors like invalid city names.
- Verify behavior automatically using `pytest` and mocked API responses.

---

## API Integration Architecture
1. **Frontend (`templates/index.html`, `static/script.js`):** Sends `GET /api/weather?city=<name>`, shows a loading message (`"Loading weather information..."`), and renders city name, temperature (`°C`), weather condition, wind speed (`km/h`), and humidity (`%`, or `N/A` if absent).
2. **Geocoding (`weather_service.geocode_city`):** Queries `https://geocoding-api.open-meteo.com/v1/search` to convert the city name to `latitude` and `longitude`.
3. **Weather Forecast (`weather_service.get_weather_for_city`):** Queries `https://api.open-meteo.com/v1/forecast` with `current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m` and maps WMO weather codes to human-readable descriptions.

---

## Error Handling and Retry Logic
- **Timeout:** Requests use `WEATHER_API_TIMEOUT` (default `5` seconds) so calls never hang indefinitely.
- **Bounded Retries:** `_request_json_with_retries` retries up to `WEATHER_MAX_RETRIES` (default `2` retries = 3 total attempts) with short backoff on `requests.Timeout`, `requests.ConnectionError`, and HTTP `429`, `500`, `502`, `503`, `504`.
- **No Retries on Permanent Errors:** Blank input (`400`) and unknown cities (`404`) raise `InvalidCityError` immediately without retrying. Non-JSON or malformed payloads raise `WeatherAPIError` (`502`).
- **No Hardcoded Secrets:** Open-Meteo requires no API key; optional runtime tuning is read from `.env.example` environment variables.

---

## Installation Instructions
```powershell
cd Task_21_API_Integration
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run Commands
```powershell
python -B app.py
```
Then open **`http://127.0.0.1:5021`** in your browser.

## Testing Instructions
Run the mocked `pytest` suite from inside `Task_21_API_Integration`:
```powershell
python -B -m pytest -p no:cacheprovider -v
```

---

## Screenshots (Placeholders)
Add real screenshots inside [`screenshots/`](./screenshots/README.txt) after running locally with an internet connection:
- `screenshots/weather_success.png` — Successful city weather card
- `screenshots/weather_loading.png` — Loading state while querying API
- `screenshots/weather_error.png` — Friendly error message for an invalid city

---

## What I Learned
- Retrying blindly on all failures wastes time on permanent errors (`404` / unknown city); retries belong strictly on transient timeouts and `5xx` server errors.
- Mocking `requests` via dependency injection (`http_get`) makes testing network timeouts, retries, and missing fields fast and deterministic.

## One Thing I Would Do Differently Next Time
- Add short-lived in-memory response caching (e.g., 5 minutes per city) to reduce duplicate calls to the public geocoding and forecast APIs.
