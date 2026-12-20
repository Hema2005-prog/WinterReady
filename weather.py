import requests


def get_weather(city=None, latitude=None, longitude=None):

    # Get coordinates if they are not already available
    if latitude is None or longitude is None:

        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=15
        )
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return None

        latitude = geo_data["results"][0]["latitude"]
        longitude = geo_data["results"][0]["longitude"]
        city_name = geo_data["results"][0]["name"]

    else:
        city_name = city or "Detected Location"

    # Fetch weather using coordinates
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m"
        ],
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_probability_max"
        ],
        "forecast_days": 7,
        "timezone": "auto"
    }

    response = requests.get(
        weather_url, params=weather_params, timeout=15
    )
    response.raise_for_status()

    data = response.json()

    current = data["current"]
    daily = data["daily"]

    return {
        "city": city_name,
        "temperature": current["temperature_2m"],
        "feels_like": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "forecast": daily
    }
def get_historical_weather(city):

    from datetime import date, timedelta

    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    geo_response = requests.get(
        geo_url, params=geo_params, timeout=15
    )
    geo_response.raise_for_status()

    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return None

    latitude = geo_data["results"][0]["latitude"]
    longitude = geo_data["results"][0]["longitude"]

    end_date = date.today() - timedelta(days=1)
    start_date = end_date - timedelta(days=6)

    history_url = "https://archive-api.open-meteo.com/v1/archive"

    history_params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum"
        ],
        "timezone": "auto"
    }

    history_response = requests.get(
        history_url, params=history_params, timeout=20
    )
    history_response.raise_for_status()

    history_data = history_response.json()

    return history_data["daily"]