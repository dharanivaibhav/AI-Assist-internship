"use strict";

const weatherForm = document.getElementById("weather-form");
const cityInput = document.getElementById("city-input");
const loadingEl = document.getElementById("loading-message");
const errorEl = document.getElementById("error-message");
const resultSection = document.getElementById("weather-result");

const resultCity = document.getElementById("result-city");
const resultTemp = document.getElementById("result-temp");
const resultCondition = document.getElementById("result-condition");
const resultWind = document.getElementById("result-wind");
const resultHumidity = document.getElementById("result-humidity");

function showError(message) {
  errorEl.textContent = message;
  errorEl.classList.remove("hidden");
  resultSection.classList.add("hidden");
}

function clearMessages() {
  errorEl.textContent = "";
  errorEl.classList.add("hidden");
}

weatherForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearMessages();

  const city = cityInput.value.trim();
  if (!city) {
    showError("Please enter a city name.");
    return;
  }

  loadingEl.classList.remove("hidden");
  resultSection.classList.add("hidden");

  try {
    const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    const data = await response.json();

    if (!response.ok) {
      showError(data.error || "Unable to fetch weather information.");
      return;
    }

    resultCity.textContent = data.city;
    resultTemp.textContent = `${data.temperature_c} °C`;
    resultCondition.textContent = data.weather_condition;
    resultWind.textContent =
      data.wind_speed_kmh !== null && data.wind_speed_kmh !== undefined
        ? `${data.wind_speed_kmh} km/h`
        : "N/A";
    resultHumidity.textContent =
      data.humidity_percent !== null && data.humidity_percent !== undefined
        ? `${data.humidity_percent}%`
        : "N/A";

    resultSection.classList.remove("hidden");
  } catch {
    showError("Network error while contacting the weather server. Please try again.");
  } finally {
    loadingEl.classList.add("hidden");
  }
});
