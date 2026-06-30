import socket

print("Testing port...")

s = socket.socket()

try:
    s.connect(("127.0.0.1", 3306))
    print("Port 3306 OPEN")
except Exception as e:
    print("ERROR:", e)

s.close()