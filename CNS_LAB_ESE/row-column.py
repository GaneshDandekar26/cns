def row_column_encrypt(text, key):
    text = text.replace(" ", "").upper()
    cols = key
    rows = (len(text) + cols - 1) // cols

    # Fill row-wise
    idx = 0
    mat = [['X'] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if idx < len(text):
                mat[r][c] = text[idx]
                idx += 1

    # Read column-wise
    cipher = ""
    for c in range(cols):
        for r in range(rows):
            cipher += mat[r][c]
    return cipher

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

while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input())
    if ch == 1:
        text = input("Enter text: ")
        key = int(input("Enter key (number): "))
        enc = row_column_encrypt(text, key)
        print("Encrypted:", enc)
    elif ch == 2:
        text = input("Enter text: ")
        key = int(input("Enter key (number): "))
        dec = row_column_decrypt(text, key)
        print("Decrypted:", dec)
    else:
        break