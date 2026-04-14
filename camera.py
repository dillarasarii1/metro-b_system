import socket
import json
import random
import time

NVR_HOST = "127.0.0.1"
NVR_PORT = 5001

camera_id = random.randint(1, 10)

while True:
    data = {
        "camera_id": camera_id,
        "station": f"Station-{camera_id}",
        "crowd_level": random.randint(0, 100)
    }

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((NVR_HOST, NVR_PORT))
        client.send(json.dumps(data).encode())
        client.close()

        print(f"[CAMERA {camera_id}] Gönderildi: {data}")

    except Exception as e:
        print("NVR bağlantı hatası:", e)

    time.sleep(3)