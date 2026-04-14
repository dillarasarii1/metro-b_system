import socket
import json

CENTRAL_HOST = "127.0.0.1"
CENTRAL_PORT = 5002

def send_to_central(data):
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((CENTRAL_HOST, CENTRAL_PORT))
        client.send(json.dumps(data).encode())
        client.close()
    except:
        print("Merkez bağlantı hatası")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 5001))
server.listen(5)

print("[NVR] Aktif...")

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()
    conn.close()

    try:
        parsed = json.loads(data)
        print("[NVR] Veri alındı:", parsed)

        send_to_central(parsed)

    except:
        print("Hatalı veri")