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

# Same RSA public key as server
p = 7
q = 17
n = p * q
phi = (p - 1) * (q - 1)
e = 5

msg = int(input("Enter a number to encrypt: "))

# Encrypt message
cipher = mod_pow(msg, e, n)
print("Cipher sent:", cipher)

# Client setup
client = socket.socket()
client.connect(("localhost", 6000))
client.send(str(cipher).encode())

# Receive decrypted message (optional)
plain = int(client.recv(1024).decode())
print("Decrypted message received from server:", plain)

client.close()
