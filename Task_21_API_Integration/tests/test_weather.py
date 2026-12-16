"""Unit tests for Task 21 Weather Service & Flask API using mocked HTTP responses."""

import sys
from pathlib import Path
from unittest.mock import MagicMock, patch
import requests
import pytest

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

import app as weather_app  # noqa: E402
import weather_service  # noqa: E402


def _mock_response(status_code: int, json_data=None, json_raises: bool = False) -> MagicMock:
    resp = MagicMock()
    resp.status_code = status_code
    if json_raises:
        resp.json.side_effect = ValueError("Invalid JSON")
    else:
        resp.json.return_value = json_data
    return resp


def test_get_weather_for_city_success_with_humidity():
    geocode_resp = _mock_response(
        200,
        {"results": [{"name": "Chennai", "country": "India", "latitude": 13.08, "longitude": 80.27}]},
    )
    forecast_resp = _mock_response(
        200,
        {
            "current": {
                "temperature_2m": 31.4,
                "relative_humidity_2m": 68,
                "weather_code": 2,
                "wind_speed_10m": 14.2,
            }
        },
    )
    mock_get = MagicMock(side_effect=[geocode_resp, forecast_resp])

    result = weather_service.get_weather_for_city("Chennai", http_get=mock_get, sleep_fn=lambda _: None)

    assert result["city"] == "Chennai, India"
    assert result["temperature_c"] == 31.4
    assert result["weather_condition"] == "Partly cloudy"
    assert result["wind_speed_kmh"] == 14.2
    assert result["humidity_percent"] == 68
    assert mock_get.call_count == 2


def test_get_weather_when_humidity_absent_returns_none():
    geocode_resp = _mock_response(
        200,
        {"results": [{"name": "Oslo", "country": "Norway", "latitude": 59.91, "longitude": 10.75}]},
    )
    forecast_resp = _mock_response(
        200,
        {"current": {"temperature_2m": 4.0, "weather_code": 0, "wind_speed_10m": 9.5}},
    )
    mock_get = MagicMock(side_effect=[geocode_resp, forecast_resp])

    result = weather_service.get_weather_for_city("Oslo", http_get=mock_get, sleep_fn=lambda _: None)

    assert result["humidity_percent"] is None
    assert result["weather_condition"] == "Clear sky"


def test_empty_city_raises_permanent_error_without_http_calls():
    mock_get = MagicMock()
    with pytest.raises(weather_service.InvalidCityError) as exc:
        weather_service.get_weather_for_city("   ", http_get=mock_get)

    assert exc.value.status_code == 400
    assert mock_get.call_count == 0


def test_unknown_city_is_not_retried():
    mock_get = MagicMock(return_value=_mock_response(200, {"results": []}))

    with pytest.raises(weather_service.InvalidCityError) as exc:
        weather_service.get_weather_for_city(
            "InvalidCityXYZ999",
            max_retries=2,
            http_get=mock_get,
            sleep_fn=lambda _: None,
        )

    assert exc.value.status_code == 404
    assert mock_get.call_count == 1


def test_transient_timeout_and_503_recover_on_retry():
    geocode_ok = _mock_response(
        200,
        {"results": [{"name": "Tokyo", "country": "Japan", "latitude": 35.68, "longitude": 139.76}]},
    )
    service_unavailable = _mock_response(503, {})
    forecast_ok = _mock_response(
        200,
        {"current": {"temperature_2m": 18.0, "relative_humidity_2m": 55, "weather_code": 1, "wind_speed_10m": 11.0}},
    )
    mock_get = MagicMock(
        side_effect=[requests.Timeout("Timed out"), geocode_ok, service_unavailable, forecast_ok]
    )
    sleep_calls = []

    result = weather_service.get_weather_for_city(
        "Tokyo",
        max_retries=2,
        http_get=mock_get,
        sleep_fn=sleep_calls.append,
    )

    assert result["city"] == "Tokyo, Japan"
    assert mock_get.call_count == 4
    assert len(sleep_calls) == 2


def test_persistent_connection_error_exhausts_retries():
    mock_get = MagicMock(side_effect=requests.ConnectionError("Network down"))

    with pytest.raises(weather_service.WeatherAPIError):
        weather_service.get_weather_for_city(
            "London",
            max_retries=2,
            http_get=mock_get,
            sleep_fn=lambda _: None,
        )

    assert mock_get.call_count == 3


def test_unexpected_json_or_missing_fields_raises_weather_api_error():
    mock_get = MagicMock(return_value=_mock_response(200, json_raises=True))
    with pytest.raises(weather_service.WeatherAPIError):
        weather_service.get_weather_for_city("Paris", max_retries=0, http_get=mock_get)


def test_flask_endpoints_handle_valid_invalid_and_upstream_errors():
    client = weather_app.app.test_client()

    home_res = client.get("/")
    assert home_res.status_code == 200
    assert b"Weather Information App" in home_res.data

    with patch("app.get_weather_for_city") as mock_service:
        mock_service.return_value = {
            "city": "London, United Kingdom",
            "temperature_c": 12.5,
            "weather_condition": "Overcast",
            "wind_speed_kmh": 16.0,
            "humidity_percent": 78,
        }
        ok_res = client.get("/api/weather?city=London")
        assert ok_res.status_code == 200
        assert ok_res.get_json()["city"] == "London, United Kingdom"

    with patch("app.get_weather_for_city", side_effect=weather_service.InvalidCityError("Not found", 404)):
        not_found_res = client.get("/api/weather?city=UnknownPlace")
        assert not_found_res.status_code == 404

    with patch("app.get_weather_for_city", side_effect=weather_service.WeatherAPIError("Upstream down")):
        err_res = client.get("/api/weather?city=London")
        assert err_res.status_code == 502
