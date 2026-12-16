# API Integration Report (Task 21)

## 1. Selected Public API
- **Provider:** Open-Meteo (`https://open-meteo.com/`)
- **Endpoints Used:**
  - Geocoding API: `https://geocoding-api.open-meteo.com/v1/search`
  - Current Weather API: `https://api.open-meteo.com/v1/forecast`
- **Authentication:** None required (public API, zero secret keys stored in code or `.env`).

---

## 2. Resilience Strategy
| Failure Mode | Classification | Handling in `weather_service.py` | HTTP Status in `app.py` |
| --- | --- | --- | --- |
| Blank / whitespace city | Permanent input error | Raises `InvalidCityError` before any HTTP request (0 retries) | `400` |
| Unknown city (`results: []`) | Permanent not-found error | Raises `InvalidCityError` immediately (no retry) | `404` |
| Network timeout / `ConnectionError` | Transient | Retries up to `max_retries` (`2`) with backoff, then raises `WeatherAPIError` | `502` |
| HTTP `429`, `500`, `502`, `503`, `504` | Transient | Retries up to `max_retries` (`2`), then raises `WeatherAPIError` | `502` |
| Malformed JSON / missing `temperature_2m` | Unexpected response | Raises `WeatherAPIError` immediately without crashing | `502` |
| Optional `relative_humidity_2m` omitted | Graceful degradation | Returns `humidity_percent: None`; UI renders `"N/A"` | `200` |

---

## 3. Automated Verification (`pytest`)
All **8 mocked unit & Flask tests** in `tests/test_weather.py` cover:
- Successful city lookup with humidity
- Missing humidity field graceful fallback (`None`)
- Blank city validation (0 HTTP calls)
- Unknown city (`404`, not retried)
- Recovery after transient `Timeout` + `503`
- Exhausting retries on persistent `ConnectionError`
- Invalid JSON payload handling
- Flask route status codes (`200`, `404`, `502`)
