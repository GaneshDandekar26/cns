ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# ---------- MODULAR INVERSE (Extended Euclid) ----------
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


# ---------- Multiply 3×3 Matrix with 3×1 Vector ----------
def mat_mult_3x3(mat, vec):
    res = []
    for i in range(3):
        val = (mat[i][0] * vec[0] +
               mat[i][1] * vec[1] +
               mat[i][2] * vec[2]) % 26
        res.append(val)
    return res


# ---------- Determinant of 3×3 Matrix ----------
def det_3x3(m):
    a,b,c = m[0]
    d,e,f = m[1]
    g,h,i = m[2]
    return (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)) % 26


# ---------- Adjoint of 3×3 Matrix ----------
def adjoint_3x3(m):
    a,b,c = m[0]
    d,e,f = m[1]
    g,h,i = m[2]

    adj = [
        [(e*i - f*h), -(b*i - c*h),  (b*f - c*e)],
        [-(d*i - f*g), (a*i - c*g), -(a*f - c*d)],
        [(d*h - e*g), -(a*h - b*g),  (a*e - b*d)]
    ]

    # mod 26 adjustment
    for r in range(3):
        for c in range(3):
            adj[r][c] %= 26
    
    return adj


# ---------- Hill Encrypt (3×3) ----------
def hill_encrypt(text, key):
    text = text.replace(" ", "").upper()

    # Pad to multiple of 3
    while len(text) % 3 != 0:
        text += "X"

    cipher = ""
    for i in range(0, len(text), 3):
        p1 = ALPHABET.index(text[i])
        p2 = ALPHABET.index(text[i+1])
        p3 = ALPHABET.index(text[i+2])
        result = mat_mult_3x3(key, [p1, p2, p3])
        cipher += ALPHABET[result[0]] + ALPHABET[result[1]] + ALPHABET[result[2]]

    return cipher


# ---------- Hill Decrypt (3×3) ----------
def hill_decrypt(cipher, key):
    det = det_3x3(key)

    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        return "Matrix NOT invertible mod 26!"

    adj = adjoint_3x3(key)

    # Inverse = det_inv * adjoint mod 26
    inv = [[(det_inv * adj[r][c]) % 26 for c in range(3)] for r in range(3)]

    plain = ""
    for i in range(0, len(cipher), 3):
        c1 = ALPHABET.index(cipher[i])
        c2 = ALPHABET.index(cipher[i+1])
        c3 = ALPHABET.index(cipher[i+2])
        result = mat_mult_3x3(inv, [c1, c2, c3])
        plain += ALPHABET[result[0]] + ALPHABET[result[1]] + ALPHABET[result[2]]

    return plain


# ---------------- MENU ----------------
while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input("Choose: "))

    if ch == 1:
        text = input("Enter text: ").upper()
        print("Enter 3x3 key matrix:")
        key = [list(map(int, input().split())) for _ in range(3)]
        print("Encrypted:", hill_encrypt(text, key))

    elif ch == 2:
        cipher = input("Enter cipher text: ").upper()
        print("Enter 3x3 key matrix:")
        key = [list(map(int, input().split())) for _ in range(3)]
        print("Decrypted:", hill_decrypt(cipher, key))

    else:
        break
