import requests
import json
from data_ingestion.config import API_KEY, CITY

def fetch_weather():
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
        
        response = requests.get(url)
        data = response.json()

        return {
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "rainfall": data.get("rain", {}).get("1h", 0)
        }

    except Exception as e:
        print("⚠️ API failed, using backup data:", e)

        # fallback to static file
        with open("data_ingestion/backup_data.json", "r") as f:
            backup = json.load(f)

        # take average from backup
        avg_temp = sum(z["temperature"] for z in backup) / len(backup)
        avg_humidity = sum(z["humidity"] for z in backup) / len(backup)
        avg_rainfall = sum(z["rainfall"] for z in backup) / len(backup)

        return {
            "temperature": avg_temp,
            "humidity": avg_humidity,
            "rainfall": avg_rainfall
        }