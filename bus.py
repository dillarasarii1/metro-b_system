import socket
import json

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 5003))
server.listen(5)

print("[BUS] Hazır...")

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()
    conn.close()

    try:
        parsed = json.loads(data)
        print(f"[BUS] ARAÇ HAREKETE GEÇTİ → {parsed}")

    except:
        print("Hatalı komut")