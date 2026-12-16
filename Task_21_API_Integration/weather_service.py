"""Weather service integrating Open-Meteo Geocoding and Forecast APIs (Task 21).

Features:
- Public Open-Meteo APIs (no secret API key required)
- Configurable timeout and bounded retries for transient network/5xx errors
- No retries for permanent errors such as empty or unknown city names
"""

import os
import time
from typing import Any, Callable, Dict, Optional
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}

DEFAULT_TIMEOUT_SECONDS = float(os.environ.get("WEATHER_API_TIMEOUT", "5"))
DEFAULT_MAX_RETRIES = int(os.environ.get("WEATHER_MAX_RETRIES", "2"))

WMO_WEATHER_CODES: Dict[int, str] = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


class InvalidCityError(ValueError):
    """Permanent client error: blank or non-existent city input (not retried)."""

    def __init__(self, message: str, status_code: int = 400) -> None:
        super().__init__(message)
        self.status_code = status_code


class WeatherAPIError(RuntimeError):
    """Upstream API error, timeout, connection failure, or unexpected payload."""


def describe_weather_code(code: Any) -> str:
    """Convert an Open-Meteo WMO weather code into a readable description."""
    if isinstance(code, bool) or not isinstance(code, int):
        return "Unknown condition"
    return WMO_WEATHER_CODES.get(code, f"Weather code {code}")


def _request_json_with_retries(
    url: str,
    params: Dict[str, Any],
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    max_retries: int = DEFAULT_MAX_RETRIES,
    http_get: Optional[Callable[..., requests.Response]] = None,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> Dict[str, Any]:
    """Perform a GET request and retry only on transient network or 429/5xx errors."""
    getter = http_get or requests.get
    last_error: Optional[Exception] = None

    for attempt in range(max_retries + 1):
        try:
            response = getter(url, params=params, timeout=timeout)
        except (requests.Timeout, requests.ConnectionError) as error:
            last_error = error
            if attempt < max_retries:
                sleep_fn(0.5 * (attempt + 1))
                continue
            raise WeatherAPIError(
                "Unable to reach the weather service due to a network or timeout error."
            ) from error
        except requests.RequestException as error:
            # Non-transient request configuration error: fail immediately without retrying.
            raise WeatherAPIError(f"Weather request failed: {error}") from error

        if response.status_code in RETRYABLE_STATUS_CODES:
            last_error = WeatherAPIError(
                f"Weather service temporarily unavailable (HTTP {response.status_code})."
            )
            if attempt < max_retries:
                sleep_fn(0.5 * (attempt + 1))
                continue
            raise last_error

        if response.status_code >= 400:
            raise WeatherAPIError(
                f"Weather service returned unexpected status code {response.status_code}."
            )

        try:
            payload = response.json()
        except ValueError as error:
            raise WeatherAPIError("Weather service returned invalid JSON.") from error

        if not isinstance(payload, dict):
            raise WeatherAPIError("Unexpected response format from weather service.")
        return payload

    raise WeatherAPIError(str(last_error) if last_error else "Weather request failed.")


def geocode_city(
    city_name: str,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    max_retries: int = DEFAULT_MAX_RETRIES,
    http_get: Optional[Callable[..., requests.Response]] = None,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> Dict[str, Any]:
    """Resolve a city name to latitude and longitude via Open-Meteo Geocoding API."""
    if not isinstance(city_name, str) or not city_name.strip():
        raise InvalidCityError("Please enter a valid city name.", status_code=400)

    cleaned_city = city_name.strip()
    data = _request_json_with_retries(
        GEOCODING_URL,
        params={"name": cleaned_city, "count": 1, "language": "en", "format": "json"},
        timeout=timeout,
        max_retries=max_retries,
        http_get=http_get,
        sleep_fn=sleep_fn,
    )

    results = data.get("results")
    if not isinstance(results, list) or not results:
        raise InvalidCityError(
            f"City '{cleaned_city}' was not found. Please check the spelling.",
            status_code=404,
        )

    location = results[0]
    if "latitude" not in location or "longitude" not in location:
        raise WeatherAPIError("Geocoding response is missing coordinates.")

    city_label = str(location.get("name") or cleaned_city)
    country = location.get("country")
    display_name = f"{city_label}, {country}" if country else city_label

    return {
        "city_name": display_name,
        "latitude": float(location["latitude"]),
        "longitude": float(location["longitude"]),
    }


def get_weather_for_city(
    city_name: str,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    max_retries: int = DEFAULT_MAX_RETRIES,
    http_get: Optional[Callable[..., requests.Response]] = None,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> Dict[str, Any]:
    """Fetch current weather details for a city using Open-Meteo public APIs."""
    location = geocode_city(
        city_name,
        timeout=timeout,
        max_retries=max_retries,
        http_get=http_get,
        sleep_fn=sleep_fn,
    )

    forecast_data = _request_json_with_retries(
        FORECAST_URL,
        params={
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        },
        timeout=timeout,
        max_retries=max_retries,
        http_get=http_get,
        sleep_fn=sleep_fn,
    )

    current = forecast_data.get("current")
    if not isinstance(current, dict) or "temperature_2m" not in current:
        raise WeatherAPIError("Weather response is missing current temperature data.")

    return {
        "city": location["city_name"],
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "temperature_c": current["temperature_2m"],
        "weather_condition": describe_weather_code(current.get("weather_code")),
        "wind_speed_kmh": current.get("wind_speed_10m"),
        "humidity_percent": current.get("relative_humidity_2m"),
    }
