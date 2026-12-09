import time
import json
import datetime
from zoneinfo import ZoneInfo
import paho.mqtt.client as mqtt
from sense_hat import SenseHat

BROKER = "test.mosquitto.org"
TOPIC = "ETSIDI/yuchun"  # 可自訂 ID

sense = SenseHat()
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)
client.loop_start()

try:
    while True:
        temp = round(sense.get_temperature(), 2)
        
        # 只有當溫度低於 12°C 時才發布
        if temp < 12.0:
            data = {
                "time": datetime.datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d %H:%M:%S"),
                "city": "Hsinchu",
                "temperature": temp
            }
            payload = json.dumps(data)
            client.publish(TOPIC, payload)
            print(f"Published (Temp < 12°C): {payload}")
        else:
            print(f"Current temp {temp}°C >= 12°C, not publishing.")
            
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    client.disconnect()
    client.loop_stop()