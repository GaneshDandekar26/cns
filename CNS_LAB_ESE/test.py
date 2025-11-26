ALPHABET ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def mono_encrypt(text ,map_key ):
    res =""

    for ch in text.upper():
        res += map_key.get(ch,ch)
    
    print("Encrypted:",res)

def mono_decrypt(text,map_key):

    rev = {v: k for k,v in map_key.items()}

    res =""

    for ch in text.upper():
        res += rev.get(ch,ch)
    
    print("Decrypted",res)
















while True:
    print("1.Encrypt,2.Decrypt,3.Exit")
    ch = int(input("Enter choice:"))
    if ch == 1:
        text = input("Enter text:")
        mapping = input("26 string:").upper()
        key_map = {ALPHABET[i] : mapping[i] for i in range (26)}
        mono_encrypt(text,key_map)

    