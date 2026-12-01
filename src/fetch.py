import requests
import time 
from pathlib import Path
import calendar

url = "https://api.energy-charts.info/public_power"

def download_month(year, month): # function inputs like (year, month)

    start_date = f"{year}-{month:02d}-01"
    last_day = calendar.monthrange(year, month)[1] # calender finds end of the months like 31,29,28 or 30
    end_date = f"{year}-{month:02d}-{last_day:02d}"
    file_path = Path(f"../data/raw/public_power_{year}-{month:02d}.json")
    if file_path.exists():
        return
    # I used try excepts block for avoid crush.
    try:
        response = requests.get(url, params={"country": "de", "start": start_date, "end": end_date}, timeout=60)
    except requests.exceptions.RequestException as error:
        print("API connection error:", year, month, error)
        return

    if response.status_code != 200:
        print("Error:", year, month, response.status_code)
        return

    file_path.write_text(response.text)
    time.sleep(2)

