import socket

def mod_pow(a, b, mod):
    result = 1
    a = a % mod
    while b > 0:
        if b % 2 == 1:
            result = (result * a) % mod
        a = (a * a) % mod
        b //= 2
    return result

p = 23
g = 5
a = 6                       # server's private key

A = mod_pow(g, a, p)        # instead of pow(g, a, p)

server = socket.socket()
server.bind(("localhost", 6000))
server.listen(1)
print("Waiting...")

conn, addr = server.accept()

conn.send(str(A).encode())        # send A

B = int(conn.recv(1024).decode()) # receive B

key = mod_pow(B, a, p)            # instead of pow(B, a, p)
print("Shared key =", key)

conn.close()
# server.close()
