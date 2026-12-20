import socket, threading

def handle(conn, addr):
    print("Connected:", addr)
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            conn.sendall(data.decode().upper().encode())
    print("Closed:", addr)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("127.0.0.1", 5000))
s.listen()
print("TCP server waiting on port 5000")
while True:
    conn, addr = s.accept()
    threading.Thread(target=handle, args=(conn, addr)).start()
