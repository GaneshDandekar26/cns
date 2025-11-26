def rail_fence_encrypt(text, depth):
    rails = ['' for _ in range(depth)]
    row, step = 0, 1

    for ch in text.replace(" ", ""):
        rails[row] += ch
        if row == 0:
            step = 1
        elif row == depth - 1:
            step = -1
        row += step
    return ''.join(rails)


def rail_fence_decrypt(cipher, depth):
    pattern = [[] for _ in range(depth)]
    row, step = 0, 1

    for i in range(len(cipher)):
        pattern[row].append(i)
        if row == 0:
            step = 1
        elif row == depth - 1:
            step = -1
        row += step

    result = [""] * len(cipher)
    idx = 0
    for r in range(depth):
        for pos in pattern[r]:
            result[pos] = cipher[idx]
            idx += 1
    return ''.join(result)

while True:
    print("\n1 Encrypt\n2 Decrypt\n3 Exit")
    ch = int(input())
    if ch == 1:
        text = input("Enter text: ")
        depth = int(input("Enter depth: "))
        enc = rail_fence_encrypt(text, depth)
        print("Encrypted:", enc)
    elif ch == 2:
        text = input("Enter text: ")
        depth = int(input("Enter depth: "))
        dec = rail_fence_decrypt(text, depth)
        print("Decrypted:", dec)
    else:
        break