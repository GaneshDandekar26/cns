# ---------- MODULAR INVERSE (using extended Euclid steps) ----------
def mod_inverse(a, b):
    r1, r2 = a, b
    s1, s2 = 1, 0

    print("\nq   r1   r2   r   s1  s2  s")   # printing steps
    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        s = s1 - q * s2

        print(q, r1, r2, r, s1, s2, s)

        r1, r2 = r2, r
        s1, s2 = s2, s

    if r1 != 1:     # inverse exists only if gcd = 1
        return None
  
    return s1 % b


# ---------- MODULAR OPERATIONS (add, sub, mul, div) ----------
def mod_add(a, b, m):
    return (a + b) % m

def mod_sub(a, b, m):
    return (a - b) % m

def mod_mul(a, b, m):
    return (a * b) % m

def mod_div(a, b, m):
    inv = mod_inverse(b, m)
    if inv is None:
        print("No modular inverse exists → division not possible.")
        return None
    return (a * inv) % m


# ----------------- USER INPUT FOR 3 CRT EQUATIONS ------------------
print("Enter the values for:")
a1 = int(input("a1: "))
m1 = int(input("m1: "))

a2 = int(input("a2: "))
m2 = int(input("m2: "))

a3 = int(input("a3: "))
m3 = int(input("m3: "))

# ---------------------- CRT CALCULATION ----------------------------
M = m1 * m2 * m3

M1 = M // m1
M2 = M // m2
M3 = M // m3

y1 = mod_inverse(M1, m1)
y2 = mod_inverse(M2, m2)
y3 = mod_inverse(M3, m3)

x = (a1*M1*y1 + a2*M2*y2 + a3*M3*y3) % M

print("\nSolution:")
print("x =", x)
print("x (mod", M, ")")


# ---------------------- MODULAR OP MENU ----------------------------
print("\nChoose operation:")
print("1. Add (a + b) mod M")
print("2. Subtract (a - b) mod M")
print("3. Multiply (a * b) mod M")
print("4. Divide (a / b) mod M")

choice = int(input("\nEnter your choice: "))

a = int(input("Enter a: "))
b = int(input("Enter b: "))

if choice == 1:
    print("Result =", mod_add(a, b, M))
elif choice == 2:
    print("Result =", mod_sub(a, b, M))
elif choice == 3:
    print("Result =", mod_mul(a, b, M))
elif choice == 4:
    print("Result =", mod_div(a, b, M))
else:
    print("Invalid choice")

