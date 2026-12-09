import time
import json
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
TOPIC = "ETSIDI/yuchun"  # 可自訂 ID

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)
client.loop_start()

try:
    while True:
        # 建立包含 string 與 float 的字典並轉成 JSON
        payload_dict = {
            "name": "sensor_01",
            "value": 25.4
        }
        json_msg = json.dumps(payload_dict)
        
        client.publish(TOPIC, json_msg)
        print(f"Sent: {json_msg}")
        
        time.sleep(3)
except KeyboardInterrupt:
    pass
finally:
    client.disconnect()
    client.loop_stop()