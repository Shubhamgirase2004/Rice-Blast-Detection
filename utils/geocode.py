import requests

def get_village_suggestions(village_query):
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": f"{village_query}, India",
        "format": "json",
        "addressdetails": 1,
        "limit": 10
    }
    headers = {"User-Agent": "rice-blast-predictor-app"}
    try:
        res = requests.get(url, params=params, headers=headers)
        res.raise_for_status()
        data = res.json()
        return [{
            "display_name": item["display_name"],
            "lat": float(item["lat"]),
            "lon": float(item["lon"])
        } for item in data]
    except Exception as e:
        print(f"❌ Error fetching village suggestions: {e}")
        return []
