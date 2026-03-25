# =========================
# STRINGS IN PYTHON — COMPLETE DEMO (WITH FULL SLICING)
# =========================

from posixpath import split


s = "  hello world  "

# -------------------------
# 1. CASE CONVERSION METHODS
# -------------------------
print("lower():", s.lower())
print("upper():", s.upper())
print("title():", s.title())
print("capitalize():", s.capitalize())

# lower():   hello world  
# upper():   HELLO WORLD  
# title():   Hello World
# capitalize():   hello world

# -------------------------
# 2. TRIMMING / CLEANING
# -------------------------
print("strip():", s.strip())
print("lstrip():", s.lstrip())
print("rstrip():", s.rstrip())

# strip(): hello world
# lstrip(): hello world
# rstrip():   hello world

# -------------------------
# 3. REPLACE & MODIFY
# -------------------------
print("replace l→x:", s.replace("l", "x"))

# replace l→x:   hexxo worxd

# -------------------------
# 4. SPLIT & JOIN
# -------------------------
words = s.strip().split()
print("split():", words)

joined = "-".join(words)
print("join():", joined)

# split(): ['hello', 'world']
# join(): hello-world

# -------------------------
# 5. SEARCHING
# -------------------------
print("find('o'):", s.find("o"))
print("count('l'):", s.count("l"))

# find('o'): 6
# count('l'): 3


# -------------------------
# 6. CHECKING START / END
# -------------------------
print("startswith('he'):", s.strip().startswith("he"))
print("endswith('ld'):", s.strip().endswith("ld"))

# startswith('he'): True
# endswith('ld'): True

# -------------------------
# 7. TYPE CHECK METHODS
# -------------------------
print("'hello'.isalpha():", "hello".isalpha())
print("'123'.isdigit():", "123".isdigit())
print("'abc123'.isalnum():", "abc123".isalnum())

# 'hello'.isalpha(): True
# '123'.isdigit(): True
# 'abc123'.isalnum(): True

# -------------------------
# 8. INDEXING & SLICING (FULL)
# -------------------------
s2 = "hello"

# Basic indexing
print("s2[0]:", s2[0])       # h
print("s2[-1]:", s2[-1])     # o

# Basic slicing
print("s2[1:4]:", s2[1:4])   # ell

# From start
print("s2[:3]:", s2[:3])     # hel

# Till end
print("s2[2:]:", s2[2:])     # llo

# Full copy
print("s2[:]:", s2[:])       # hello

# With step
print("s2[::2]:", s2[::2])   # hlo

# Reverse using step
print("s2[::-1]:", s2[::-1]) # olleh

# Negative slicing
print("s2[-4:-1]:", s2[-4:-1])  # ell


# -------------------------
# 9. CHARACTER BY CHARACTER
# -------------------------
print("\nCharacter iteration:")
for ch in s2:
    print(ch, end=" ")

# Character iteration:
# h e l l o

print("\n\nIndex + Character:")
for i in range(len(s2)):
    print(f"index {i} → {s2[i]}")

# Index + Character:
# index 0 → h
# index 1 → e
# index 2 → l
# index 3 → l
# index 4 → o

# -------------------------
# 10. EXTRA TRICKS
# -------------------------

# Substring check
print("\n'san' in 'santhosh':", "san" in "santhosh")

# 'san' in 'santhosh': True

# Multiplication
print("ha" * 3) #hahaha

# ASCII
print("ord('a'):", ord('a'))
print("chr(97):", chr(97))

# ord('a'): 97
# chr(97): a

# Lexicographical comparison
print("'apple' < 'banana':", "apple" < "banana")

# 'apple' < 'banana': True
# Immutability proof
try:
    s2[0] = 'H'
except TypeError as e:
    print("Immutability error:", e)

#if you want to modify string, you need to create a new one using list conversion
s3=s2
s3=list(s3)
s3[0]='H'
s3="".join(s3)
print("Modified string:", s3)
print("Original string:", s2)

# -------------------------
# 🔥 FINAL NOTES
# -------------------------

# SLICING FORMAT:
# s[start : end : step]

# Key points:
# → start inclusive, end exclusive
# → step controls jump
# → negative step reverses direction

# Examples:
# s[::]     → full copy
# s[::-1]   → reverse
# s[::2]    → skip characters