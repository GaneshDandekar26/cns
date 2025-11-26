ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def vernam_encrypt(text, key):
    res = ""
    for a, b in zip(text.upper(), key.upper()):
        res += ALPHABET[(ALPHABET.index(a) ^ ALPHABET.index(b)) % 26]
    return res


def vernam_decrypt(cipher, key):
    return vernam_encrypt(cipher, key)

while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input())
    if ch == 1:
        text = input("Enter text: ")
        key = input("Enter key: ")
        enc = vernam_encrypt(text, key)
        print("Encrypted:", enc)
    elif ch == 2:
        text = input("Enter text: ")
        key = input("Enter key: ")
        dec = vernam_decrypt(text, key)
        print("Decrypted:", dec)
    else:
        break