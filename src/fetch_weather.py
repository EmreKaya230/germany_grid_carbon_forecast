import requests
import time 
from pathlib import Path


url = "https://historical-forecast-api.open-meteo.com/v1/forecast"
hourly = "wind_speed_100m,cloud_cover,temperature_2m,shortwave_radiation"

def download_weather(name, lat, lon):
    start_date = "2023-04-01"
    end_date = "2026-10-31"
    file_path = Path(f"../data/raw/weather_{name}.json")
    if file_path.exists():
        return
    try:
        response = requests.get(url,params={"latitude": lat, "longitude": lon, "start_date": start_date,
        "end_date": end_date, "hourly": hourly, "timezone": "GMT"}, timeout= 240)
    except requests.exceptions.RequestException as error:
        print("API connection error:", name, error)
        return

    if response.status_code != 200:
        print("Error:",name, response.status_code)
        return
    file_path.write_text(response.text)
    time.sleep(2)