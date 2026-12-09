import json
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
TOPIC = "ETSIDI/yuchun"

def on_connect(client, userdata, flags, reason_code, properties):
    if not reason_code.is_failure:
        print(f"Subscribed to {TOPIC}")
        client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode("utf-8"))
        # 題目要求顯示 temperature data
        print(f"Received Temperature: {data['temperature']} °C")
    except (json.JSONDecodeError, KeyError) as e:
        print(f"Invalid message format: {e}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, 1883, 60)

try:
    client.loop_forever()
except KeyboardInterrupt:
    pass
finally:
    client.disconnect()