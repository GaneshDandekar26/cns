ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def mono_encrypt(text ,key_map):
    res = ""
    for ch in text.upper():
        res += key_map.get(ch,ch)

    print("Encrypted:",res)
    


def mono_decrypt(text ,key_map):
    rev = {v: k for k, v in key_map.items()}
    
    res = ""
    for ch in text.upper():
        res += rev.get(ch,ch)

    print("Decrypted:",res)

    

while True:
    print("1.Encrypt,2.Decrypt,3.Exit")
    ch = int(input("Enter choice:"))
    if ch == 1:
        text = input("Enter text:")
        mapping = input("Enter 26 - letter key:").upper()
        key_map = {ALPHABET[i]: mapping[i] for i in range (26)}
        mono_encrypt(text,key_map)

    elif ch == 2:
        text = input("Enter text:")
        mapping = input("Enter 26 - letter key:").upper()
        key_map = {ALPHABET[i]: mapping[i] for i in range (26)}
        mono_decrypt(text,key_map)

    else:
        break