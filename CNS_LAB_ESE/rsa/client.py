import socket

msg = int(input("Enter number: "))

p, q = 11, 13
n = p * q
e = 7

cipher = pow(msg, e, n)

client = socket.socket()
client.connect(("localhost", 5000))
client.send(str(cipher).encode())

plain = client.recv(1024).decode()
print("Decrypted =", plain)

client.close()
