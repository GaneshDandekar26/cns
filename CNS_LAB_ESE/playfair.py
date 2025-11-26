PLAYFAIR_ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def playfair_matrix(key):
    key = key.upper().replace("J", "I")

    clean_key = ""
    for ch in key:
        if ch not in clean_key and ch in PLAYFAIR_ALPHABET:
            clean_key += ch

    for ch in PLAYFAIR_ALPHABET:
        if ch not in clean_key:
            clean_key += ch

    matrix = []
    idx = 0
    for r in range(5):
        row = []
        for c in range(5):
            row.append(clean_key[idx])
            idx += 1
        matrix.append(row)

    return matrix


def find_position(matrix, ch):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c
    return None

def prepare_text(text):
    text = text.upper().replace("J", "I")
    cleaned = ""
    i = 0

    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
        else:
            b = "X"

        if a == b:
            cleaned += a + "X"
            i += 1
        else:
            cleaned += a + b
            i += 2

    if len(cleaned) % 2 != 0:
        cleaned += "X"
    return cleaned


def playfair_encrypt(text, key):
    matrix = playfair_matrix(key)
    prepared = prepare_text(text)
    res = ""

    for i in range(0, len(prepared), 2):
        a, b = prepared[i], prepared[i + 1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            res += matrix[r1][(c1 + 1) % 5]
            res += matrix[r2][(c2 + 1) % 5]
        elif c1 == c2:
            res += matrix[(r1 + 1) % 5][c1]
            res += matrix[(r2 + 1) % 5][c2]
        else:
            res += matrix[r1][c2]
            res += matrix[r2][c1]

    return res

def playfair_decrypt(cipher, key):
    matrix = playfair_matrix(key)
    res = ""

    for i in range(0, len(cipher), 2):
        a, b = cipher[i], cipher[i + 1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            res += matrix[r1][(c1 - 1) % 5]
            res += matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:
            res += matrix[(r1 - 1) % 5][c1]
            res += matrix[(r2 - 1) % 5][c2]
        else:
            res += matrix[r1][c2]
            res += matrix[r2][c1]

    return res

while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input())
    if ch == 1:
        text = input("Enter text: ")
        key = input("Enter key: ")
        enc = playfair_encrypt(text, key)
        print("Encrypted:", enc)
    elif ch == 2:
        text = input("Enter text: ")
        key = input("Enter key: ")
        dec = playfair_decrypt(text, key)
        print("Decrypted:", dec)
    else:
        break