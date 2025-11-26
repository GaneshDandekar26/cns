# --------------------------------------------------------
# FAST MODULAR EXPONENTIATION  (Replaces pow(a,b,c))
# --------------------------------------------------------
def mod_pow(a, b, mod):
    result = 1
    a = a % mod

    while b > 0:
        if b % 2 == 1:      # if exponent is odd
            result = (result * a) % mod

        a = (a * a) % mod   # square the base
        b //= 2             # divide exponent by 2

    return result


# --------------------------------------------------------
# CAESAR CIPHER (Shift characters)
# --------------------------------------------------------
def caesar_encrypt(text, shift):
    ans = ""
    for ch in text:
        ans += chr((ord(ch) + shift) % 256)
    return ans

def caesar_decrypt(text, shift):
    ans = ""
    for ch in text:
        ans += chr((ord(ch) - shift) % 256)
    return ans


# --------------------------------------------------------
# MODULAR INVERSE (simple) - used for RSA private key
# --------------------------------------------------------
def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


# --------------------------------------------------------
# RSA KEYS (small primes for demo)
# --------------------------------------------------------
def rsa_keygen():
    p = 11
    q = 13
    n = p * q             # modulus
    phi = (p - 1) * (q - 1)

    e = 7                 # public exponent
    d = mod_inverse(e, phi)

    return (e, n), (d, n)


# --------------------------------------------------------
# RSA ENCRYPT / DECRYPT WITHOUT pow(a,b,c)
# --------------------------------------------------------
def rsa_encrypt_char(ch, public_key):
    e, n = public_key
    return mod_pow(ord(ch), e, n)

def rsa_decrypt_char(num, private_key):
    d, n = private_key
    return chr(mod_pow(num, d, n))


# --------------------------------------------------------
# ----------------------- MAIN PROGRAM --------------------
# --------------------------------------------------------
public_key, private_key = rsa_keygen()

print("Public Key:", public_key)
print("Private Key:", private_key)

msg = input("\nEnter message: ")
shift = int(input("Enter Caesar shift value: "))

# 1️⃣ Caesar encryption
caesar_out = caesar_encrypt(msg, shift)
print("\nAfter Caesar Cipher:", caesar_out)

# 2️⃣ RSA encryption for each character
rsa_cipher = [rsa_encrypt_char(c, public_key) for c in caesar_out]
print("\nAfter RSA Encryption:", rsa_cipher)

# ----------------------- DECRYPTION -----------------------

# Step 1: RSA decryption
rsa_plain = "".join(rsa_decrypt_char(c, private_key) for c in rsa_cipher)
print("\nAfter RSA Decryption:", rsa_plain)

# Step 2: Reverse Caesar shift
final_plain = caesar_decrypt(rsa_plain, shift)
print("\nFinal Decrypted Message:", final_plain)
