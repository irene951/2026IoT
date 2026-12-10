import time
import json
import datetime
from zoneinfo import ZoneInfo
import requests
from sense_hat import SenseHat

WRITE_API_KEY = "8VSHK0EMJW1A9AFY"
URL = "https://api.thingspeak.com/update"

sense = SenseHat()
#city = input("Enter city name (e.g., Hsinchu): ")
#tz_name = input("Enter timezone (e.g., Asia/Taipei, Europe/Madrid): ")

while True:
    temp = round(sense.get_temperature(), 2)
    data = {
        "time": datetime.datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d %H:%M:%S"),
        "city": "Hsinchu", #city
        "temperature": temp
    }
    json_str = json.dumps(data)
    
    # 將溫度存入 field1，並把完整 JSON 存入 field2
    params = {
        "api_key": WRITE_API_KEY,
        "field1": temp,
        "field2": json_str
    }
    
    response = requests.get(URL, params=params)
    print(f"Uploaded (Entry ID: {response.text}): {json_str}")
    
    time.sleep(5)
