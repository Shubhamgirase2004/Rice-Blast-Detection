import questionary
from utils.geocode import get_village_suggestions
from utils.weather_api import fetch_weather_data
from model.predictor import predict_rice_blast

print("🌾 Rice Blast Predictor - India Edition")

# Step 1: Ask user for village name
village_input = questionary.text("🔎 Type village name (India):").ask()
village_options = get_village_suggestions(village_input)

if not village_options:
    print("❌ No village suggestions found.")
    exit()

# Step 2: Let user choose from matches
selected_display = questionary.select(
    "📍 Select your village:",
    choices=[v["display_name"] for v in village_options]
).ask()

selected_village = next(v for v in village_options if v["display_name"] == selected_display)
lat, lon = selected_village["lat"], selected_village["lon"]

print(f"\n✅ Selected: {selected_display}")
print(f"🌐 Coordinates: {lat}, {lon}")

# Step 3: Fetch weather data
df_weather = fetch_weather_data(lat, lon)

if df_weather.empty:
    print("⚠️ No weather data found.")
    exit()

# Step 4: Run prediction
df_result = predict_rice_blast(df_weather)

# Step 5: Show risky slots
risky = df_result[df_result["Risk"] == 1]

if risky.empty:
    print("✅ No Rice Blast risk detected in the next 72 hours.")
else:
    print("\n⚠️ High Risk Detected:\n")
    for _, row in risky.iterrows():
        print(f"🕒 {row['Time']}")
        print(f"🌡️ Temp: {row['Temp']}°C | 💧 Humidity: {row['Humidity']}%")
        print(f"🌧️ Rain: {row['Rain']} mm/hr | ☁️ Cloud: {row['CloudCover']}%")
        print("❗️ Prediction: RICE BLAST POSSIBLE\n" + "-"*40)
