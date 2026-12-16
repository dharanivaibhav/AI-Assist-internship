"""Flask web application for the Weather Information App (Task 21)."""

import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from weather_service import InvalidCityError, WeatherAPIError, get_weather_for_city

load_dotenv()

app = Flask(__name__)


@app.get("/")
def home():
    """Render the responsive weather search page."""
    return render_template("index.html")


@app.get("/api/weather")
def api_weather():
    """Return current weather JSON for a requested ?city= query parameter."""
    city = request.args.get("city", "")
    try:
        weather = get_weather_for_city(city)
    except InvalidCityError as error:
        return jsonify({"error": str(error)}), error.status_code
    except WeatherAPIError as error:
        return jsonify({"error": str(error)}), 502

    return jsonify(weather), 200


if __name__ == "__main__":
    port = int(os.environ.get("FLASK_PORT", "5021"))
    app.run(host="127.0.0.1", port=port, debug=False)
