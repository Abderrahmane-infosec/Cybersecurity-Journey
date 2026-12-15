import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 5000

client.connect((HOST, PORT))
print("Connected to server!")

message = "Hello From TCP Client!"
client.sendall(message.encode())

response = client.recv(1024)
print(f"Server: {response.decode()}")

client.close()
