import socket

# Fast modular exponentiation
def mod_pow(a, b, mod):
    result = 1
    a = a % mod
    while b > 0:
        if b % 2 == 1:
            result = (result * a) % mod
        a = (a * a) % mod
        b //= 2
    return result

# Modular inverse using Extended Euclidean Algorithm
def mod_inverse(e, phi):
    r1, r2 = e, phi
    t1, t2 = 0, 1
    while r2 != 0:
        q = r1 // r2
        r = r1 - q * r2
        t = t1 - q * t2
        r1, r2 = r2, r
        t1, t2 = t2, t
    if r1 != 1:
        return None
    return t1 % phi

# RSA key generation (example small primes)
p = 7
q = 17
n = p * q
phi = (p - 1) * (q - 1)
e = 5
d = mod_inverse(e, phi)

# Server setup
server = socket.socket()
server.bind(("localhost", 6000))
server.listen(1)
print("Server waiting for connection...")

conn, addr = server.accept()
print("Connected with", addr)

# Receive cipher
cipher = int(conn.recv(1024).decode())

# Decrypt message
plain = mod_pow(cipher, d, n)
print("Decrypted message:", plain)

# Send decrypted message back (optional)
conn.send(str(plain).encode())

conn.close()
server.close()
