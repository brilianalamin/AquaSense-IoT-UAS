"""
AquaSense MQTT Client Simulator
Mensimulasikan nilai sensor sentuh/lingkungan untuk demonstrasi UAS.
Data simulasi, bukan hasil pembacaan sensor fisik.
"""
import json
import os
import random
import time
from datetime import datetime, timezone

import paho.mqtt.client as mqtt

MQTT_HOST = os.getenv("MQTT_HOST", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "aquasense/monitoring")
INTERVAL = float(os.getenv("PUBLISH_INTERVAL", "2"))

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print(f"[CONNECTED] MQTT broker {MQTT_HOST}:{MQTT_PORT}")
    else:
        print(f"[ERROR] MQTT connection failed: {reason_code}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="aquasense-python-client")
client.on_connect = on_connect

while True:
    try:
        print("[INFO] Connecting to MQTT...")
        client.connect(MQTT_HOST, MQTT_PORT, keepalive=60)
        client.loop_start()
        break
    except OSError as exc:
        print(f"[WAIT] Broker belum siap: {exc}")
        time.sleep(3)

touch_value = 1600
counter = 0

try:
    while True:
        # Nilai simulasi dibuat berfluktuasi seperti pembacaan sensor.
        touch_value = max(1100, min(2000, touch_value + random.randint(-85, 85)))
        # Sesekali simulasi sentuhan dengan nilai lebih rendah.
        if counter % 12 == 0:
            touch_value = random.randint(1150, 1450)

        status = "TERSENTUH" if touch_value < 1800 else "TIDAK TERSENTUH"
        payload = {
            "device": "AquaSense-Simulator",
            "nilai_touch": touch_value,
            "status": status,
            "suhu_simulasi": round(random.uniform(26.0, 34.0), 1),
            "kelembapan_simulasi": round(random.uniform(45.0, 80.0), 1),
            "timestamp": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
        }
        info = client.publish(MQTT_TOPIC, json.dumps(payload), qos=1)
        info.wait_for_publish()
        print(f"[PUBLISH] {MQTT_TOPIC} -> {json.dumps(payload)}")
        counter += 1
        time.sleep(INTERVAL)
except KeyboardInterrupt:
    print("\\n[STOP] Simulator dihentikan.")
finally:
    client.loop_stop()
    client.disconnect()
