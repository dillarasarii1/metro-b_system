import socket
import json

BUS_HOST = "127.0.0.1"
BUS_PORT = 5003

def send_bus(station, crowd):
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((BUS_HOST, BUS_PORT))

        msg = {
            "action": "dispatch",
            "station": station,
            "crowd": crowd
        }

        client.send(json.dumps(msg).encode())
        client.close()

        print("[CENTRAL] Metrobüs gönderildi")

    except:
        print("Bus bağlantı hatası")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 5002))
server.listen(5)

print("[CENTRAL] Çalışıyor...")

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()
    conn.close()

    try:
        parsed = json.loads(data)
        print("[CENTRAL] Gelen:", parsed)

        if parsed["crowd_level"] > 70:
            print("YOĞUNLUK → BUS GÖNDERİLİYOR")
            send_bus(parsed["station"], parsed["crowd_level"])
        else:
            print("Normal yoğunluk")

    except:
        print("Hatalı veri")