import websocket
import json
import time
import random

ws = websocket.WebSocket()
ws.connect("ws://127.0.0.1:8000/ws/sensor/")

print("Sensor connected")

while True:

    data = {
        "temperature": random.randint(25, 40),
        "humidity": random.randint(40, 90),
        "soil": random.randint(10, 60)
    }

    ws.send(json.dumps(data))

    print("Sent:", data)

    time.sleep(2)