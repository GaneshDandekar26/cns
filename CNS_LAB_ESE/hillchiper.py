ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# ----------- Modular Inverse Using Your Function -----------
def mod_inverse(a, b):
    r1, r2 = a, b
    s1, s2 = 1, 0
    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        s = s1 - q * s2
        r1, r2 = r2, r
        s1, s2 = s2, s

    if r1 != 1:
        return None
    return s1 % b


# ----------- Matrix Multiply (2×2 × 2×1) -----------
def mat_mult_2x2(mat, vec):
    a, b = mat[0]
    c, d = mat[1]
    x, y = vec
    return [
        (a*x + b*y) % 26,
        (c*x + d*y) % 26
    ]


# ----------- Hill Encrypt (2×2) -----------
def hill_encrypt(text, key):
    text = text.replace(" ", "").upper()

    # pad if odd
    if len(text) % 2 != 0:
        text += "X"

    cipher = ""
    for i in range(0, len(text), 2):
        p1 = ALPHABET.index(text[i])
        p2 = ALPHABET.index(text[i+1])
        result = mat_mult_2x2(key, [p1, p2])
        cipher += ALPHABET[result[0]] + ALPHABET[result[1]]

    return cipher


# ----------- Hill Decrypt (2×2) -----------
def hill_decrypt(cipher, key):
    # Determinant
    a, b = key[0]
    c, d = key[1]
    det = (a*d - b*c) % 26

    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        return "Matrix NOT invertible mod 26!"

    # Adjoint of 2×2 matrix
    adj = [
        [ d % 26, (-b) % 26 ],
        [ (-c) % 26,  a % 26 ]
    ]

    # Inverse matrix = det_inv * adj
    inv_key = [
        [(det_inv * adj[0][0]) % 26, (det_inv * adj[0][1]) % 26],
        [(det_inv * adj[1][0]) % 26, (det_inv * adj[1][1]) % 26]
    ]

    plain = ""
    for i in range(0, len(cipher), 2):
        c1 = ALPHABET.index(cipher[i])
        c2 = ALPHABET.index(cipher[i+1])
        result = mat_mult_2x2(inv_key, [c1, c2])
        plain += ALPHABET[result[0]] + ALPHABET[result[1]]

    return plain


# ---------------- MENU DRIVEN ----------------
while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input("Choose: "))

    if ch == 1:
        text = input("Enter text: ").upper()
        print("Enter 2x2 key matrix:")
        key = [list(map(int, input().split())) for _ in range(2)]
        print("Encrypted:", hill_encrypt(text, key))

    elif ch == 2:
        cipher = input("Enter cipher text: ").upper()
        print("Enter 2x2 key matrix:")
        key = [list(map(int, input().split())) for _ in range(2)]
        print("Decrypted:", hill_decrypt(cipher, key))

    else:
        break
