import time
import json
import paho.mqtt.client as mqtt
from sense_hat import SenseHat

BROKER = "test.mosquitto.org"
TOPIC = "ETSIDI/yuchun"

sense = SenseHat()
sense.clear()

def on_connect(client, userdata, flags, reason_code, properties):
    if not reason_code.is_failure:
        print(f"Connected and subscribed to {TOPIC}")
        client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    try:
        # A) 解析 JSON 並印出數值
        data = json.loads(msg.payload.decode("utf-8"))
        print(f"Received -> Name: {data['name']}, Value: {data['value']}")
        
        # B) 收到訊息時點亮 Sense HAT LED 2 秒
        sense.clear(0, 255, 0)  # 整片 LED 亮綠燈
        time.sleep(2)           # 維持 2 秒
        sense.clear()           # 熄滅 LED
        
    except (json.JSONDecodeError, KeyError) as e:
        print(f"Invalid message: {e}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, 1883, 60)

try:
    client.loop_forever()
except KeyboardInterrupt:
    pass
finally:
    sense.clear()
    client.disconnect()