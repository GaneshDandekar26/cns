def row_column_encrypt(text, key):
    text = text.replace(" ", "").upper()
    cols = key
    rows = (len(text) + cols - 1) // cols

    idx = 0
    mat = [['X'] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if idx < len(text):
                mat[r][c] = text[idx]
                idx += 1

    cipher = ""
    for c in range(cols):
        for r in range(rows):
            cipher += mat[r][c]
    return cipher

def double_row_column_encrypt(text, key1, key2):
    first = row_column_encrypt(text, key1)
    second = row_column_encrypt(first, key2)
    return second

def row_column_decrypt(cipher, key):
    cipher = cipher.replace(" ", "").upper()
    cols = key
    rows = len(cipher) // cols

    mat = [[''] * cols for _ in range(rows)]
    idx = 0
    for c in range(cols):
        for r in range(rows):
            mat[r][c] = cipher[idx]
            idx += 1

    plain = ""
    for r in range(rows):
        for c in range(cols):
            plain += mat[r][c]
    return plain

def double_row_column_decrypt(cipher, key1, key2):
    first = row_column_decrypt(cipher, key2)
    second = row_column_decrypt(first, key1)
    return second


while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input())
    if ch == 1:
        text = input("Enter text: ")
        key1 = int(input("Enter key1 (number): "))
        key2 = int(input("Enter key2 (number): "))
        enc = double_row_column_encrypt(text, key1, key2)
        print("Encrypted:", enc)
    elif ch == 2:
        text = input("Enter text: ")
        key1 = int(input("Enter key1 (number): "))
        key2 = int(input("Enter key2 (number): "))
        dec = double_row_column_decrypt(text, key1, key2)
        print("Decrypted:", dec)
    else:
        break