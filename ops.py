# =========================
# PYTHON OPERATORS — COMPLETE DEMO
# =========================

# -------------------------
# 1. ARITHMETIC OPERATORS
# -------------------------
a = 10
b = 3

print("Arithmetic Operators:")
print("a + b =", a + b)     # Addition → 13
print("a - b =", a - b)     # Subtraction → 7
print("a * b =", a * b)     # Multiplication → 30
print("a / b =", a / b)     # Division (float) → 3.333...
print("a // b =", a // b)   # Floor division → 3
print("a % b =", a % b)     # Modulus (remainder) → 1
print("a ** b =", a ** b)   # Power → 1000


# -------------------------
# 2. COMPARISON OPERATORS
# -------------------------
print("\nComparison Operators:")
print("a == b:", a == b)    # Equal → False
print("a != b:", a != b)    # Not equal → True
print("a > b:", a > b)      # Greater than → True
print("a < b:", a < b)      # Less than → False
print("a >= b:", a >= b)    # Greater or equal → True
print("a <= b:", a <= b)    # Less or equal → False


# -------------------------
# 3. LOGICAL OPERATORS
# -------------------------
x = True
y = False

print("\nLogical Operators:")
print("x and y:", x and y)  # True only if BOTH are True → False
print("x or y:", x or y)    # True if ANY one is True → True
print("not x:", not x)      # Negation → False


# -------------------------
# 4. MEMBERSHIP OPERATORS
# -------------------------
lst = [1, 2, 3, 4]
text = "santhosh"

print("\nMembership Operators:")
print("2 in lst:", 2 in lst)            # Checks presence → True
print("5 not in lst:", 5 not in lst)    # Checks absence → True
print("'san' in text:", "san" in text)  # Substring check → True


# -------------------------
# 5. IDENTITY OPERATORS
# -------------------------
a = [1, 2, 3]
b = a              # same object
c = [1, 2, 3]      # different object (same value)

print("\nIdentity Operators:")
print("a is b:", a is b)        # True → same memory reference
print("a is c:", a is c)        # False → different objects
print("a == c:", a == c)        # True → values are equal
print("a is not c:", a is not c)  # True → not same object


# =========================
# 🔥 FINAL NOTES
# =========================

# ==  → compares VALUES
# is  → compares MEMORY (object identity)

# Example:
# a == c → True  (same content)
# a is c → False (different objects)

# This is very important for interviews and GATE questions.