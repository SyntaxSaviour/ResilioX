from data_ingestion.data_cleaner import generate_clean_data

def get_data_dict():
    raw_data = generate_clean_data()
    
    formatted = {}

    for zone in raw_data:
        formatted[zone["zone"]] = {
            "rainfall": zone["rainfall"],
            "traffic": zone["traffic_density"],
            "temp": zone["temperature"]
        }

    return formatted