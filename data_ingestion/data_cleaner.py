from data_ingestion.config import ZONES
from data_ingestion.simulator import simulate_traffic
from data_ingestion.data_fetcher import fetch_weather
from datetime import datetime
import random

def generate_clean_data():
    weather = fetch_weather()

    city_data = []

    for zone in ZONES:
        data = {
            "zone": zone,
            "temperature": validate_data(weather["temperature"] + random.randint(-2, 2), 20, 45),
            "humidity": weather["humidity"],
            "rainfall": validate_data(weather["rainfall"] + random.randint(-5, 5), 0, 200),
            "status": "active",
            "traffic_density": simulate_traffic(),
            "timestamp": datetime.now().isoformat()
        }

        city_data.append(data)

    print("Generated Data:", city_data)  # debug log

    return city_data

def validate_data(value, min_val, max_val):
    return max(min(value, max_val), min_val)