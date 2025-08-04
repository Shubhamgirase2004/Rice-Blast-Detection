import requests
import pandas as pd

def fetch_weather_data(lat, lon):
    print("📡 Fetching weather from Tomorrow.io...")
    url = "https://api.tomorrow.io/v4/weather/forecast"
    params = {
        "location": f"{lat},{lon}",
        "timesteps": "1h",
        "apikey": "Sv3T3w9acvsdOvMQPnvKKwgnAJv9fhbR",
        "units": "metric"
    }

    try:
        res = requests.get(url, params=params)
        res.raise_for_status()
        data = res.json()

        hourly = data["timelines"]["hourly"]
        records = []
        for item in hourly:
            time = pd.to_datetime(item["time"])
            values = item["values"]
            records.append({
                "Time": time,
                "Temp": values.get("temperature"),
                "Humidity": values.get("humidity"),
                "Rain": values.get("rainIntensity", 0),
                "CloudCover": values.get("cloudCover", 0),
                "WindSpeed": values.get("windSpeed", 0)
            })

        return pd.DataFrame(records)

    except Exception as e:
        print(f"❌ Weather fetch failed: {e}")
        return pd.DataFrame()
