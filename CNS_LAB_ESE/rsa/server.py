import socket

# RSA keys (simple for demo)
p, q = 11, 13
n = p * q
phi = (p - 1) * (q - 1)
e = 7
d = pow(e, -1, phi)

server = socket.socket()
server.bind(("localhost", 5000))
server.listen(1)
print("Server waiting...")

conn, addr = server.accept()
cipher = int(conn.recv(1024).decode())
plain = pow(cipher, d, n)

conn.send(str(plain).encode())
conn.close()
server.close()
