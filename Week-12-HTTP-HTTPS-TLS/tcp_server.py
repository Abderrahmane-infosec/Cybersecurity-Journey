import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 5000

server.bind((HOST,PORT))

server.listen()
print(f"Server listening on {HOST}:{PORT}")

conn, address = server.accept()
print(f"Connected by {address}")

data = conn.recv(1024)
print(f"Client: {data.decode()}")

conn.sendall("Message received!".encode())

conn.close()
server.close()
