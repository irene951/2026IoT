import requests

CHANNEL_ID = "3579270"
READ_API_KEY = "GAGMD97QGDT4STL3"  # 若 Channel 設為 Public 可省略此參數

# 讀取最新一筆 (last.json)
URL = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds/last.json"
params = {"api_key": READ_API_KEY}

response = requests.get(URL, params=params)
last_entry = response.json()

print("Last message from ThingSpeak:")
print("Created at:", last_entry.get("created_at"))
print("Temperature (field1):", last_entry.get("field1"))
print("Full JSON (field2):", last_entry.get("field2"))