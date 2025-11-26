import socket

p = 23
g = 5
b = 15
B = pow(g, b, p)

client = socket.socket()
client.connect(("localhost", 6000))

A = int(client.recv(1024).decode())
client.send(str(B).encode())

key = pow(A, b, p)
print("Shared key =", key)

client.close()
