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
b = 15                          # client's private key

B = mod_pow(g, b, p)            # instead of pow(g, b, p)

client = socket.socket()
client.connect(("localhost", 6000))

A = int(client.recv(1024).decode())   # receive A
client.send(str(B).encode())          # send B

key = mod_pow(A, b, p)                # instead of pow(A, b, p)
print("Shared key =", key)

client.close()
