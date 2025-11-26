ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def vigenere_encrypt(text, key):
    res, j = "", 0
    key = key.upper()
    for ch in text.upper():
        if ch.isalpha():
            k = ALPHABET.index(key[j % len(key)])
            res += ALPHABET[(ALPHABET.index(ch) + k) % 26]
            j += 1
        else:
            res += ch
    return res


def vigenere_decrypt(text, key):
    res, j = "", 0
    key = key.upper()
    for ch in text.upper():
        if ch.isalpha():
            k = ALPHABET.index(key[j % len(key)])
            res += ALPHABET[(ALPHABET.index(ch) - k) % 26]
            j += 1
        else:
            res += ch
    return res

while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input())
    if ch == 1:
        text = input("Enter text: ")
        key = input("Enter key: ")
        enc = vigenere_encrypt(text, key)
        print("Encrypted:", enc)
    elif ch == 2:
        text = input("Enter text: ")
        key = input("Enter key: ")
        dec = vigenere_decrypt(text, key)
        print("Decrypted:", dec)
    else:
        break