import socket, sys

name = sys.argv[1] if len(sys.argv) > 1 else "client"
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("127.0.0.1", 5000))

for msg in [f"hello from {name}", "distributed systems"]:
    s.sendall(msg.encode())
    print("Reply:", s.recv(1024).decode())
s.close()
