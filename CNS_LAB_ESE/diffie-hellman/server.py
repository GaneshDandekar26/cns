import socket

p = 23
g = 5
a = 6
A = pow(g, a, p)

server = socket.socket()
server.bind(("localhost", 6000))
server.listen(1)
print("Waiting...")

conn, addr = server.accept()
conn.send(str(A).encode())

B = int(conn.recv(1024).decode())
key = pow(B, a, p)

print("Shared key =", key)
conn.close()
#server.close()
