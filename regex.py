# =========================
# PYTHON REGEX — COMPLETE DEMO (WITH OUTPUTS)
# =========================

import re

text = "My phone number is 9876543210 and email is test123@gmail.com"

# -------------------------
# 1. MATCH (checks only at beginning)
# -------------------------
result = re.match(r"My", text)
print("match:", result.group() if result else None)
# OUTPUT: My

result = re.match(r"phone", text)
print("match (fail):", result)
# OUTPUT: None


# -------------------------
# 2. SEARCH (find anywhere)
# -------------------------
result = re.search(r"phone", text)
print("search:", result.group())
# OUTPUT: phone


# -------------------------
# 3. FINDALL (returns list)
# -------------------------
numbers = re.findall(r"\d+", text)
print("findall numbers:", numbers)
# OUTPUT: ['9876543210', '123']


# -------------------------
# 4. SPLIT
# -------------------------
split_text = re.split(r"\s", text)
print("split:", split_text[:5])
# OUTPUT (first 5): ['My', 'phone', 'number', 'is', '9876543210']


# -------------------------
# 5. SUB (replace)
# -------------------------
new_text = re.sub(r"\d+", "XXXX", text)
print("sub:", new_text)
# OUTPUT: My phone number is XXXX and email is testXXXX@gmail.com


# -------------------------
# 6. BASIC PATTERNS
# -------------------------

# \d → digits
print(re.findall(r"\d", text))
# OUTPUT: ['9','8','7','6','5','4','3','2','1','0','1','2','3']

# \w → letters + digits + underscore
print(re.findall(r"\w+", text)[:5])
# OUTPUT (first 5): ['My', 'phone', 'number', 'is', '9876543210']

# \s → spaces
print(len(re.findall(r"\s", text)))
# OUTPUT: (number of spaces, depends on text)


# -------------------------
# 7. CUSTOM PATTERNS
# -------------------------

# Find email
email = re.findall(r"\w+@\w+\.\w+", text)
print("email:", email)
# OUTPUT: ['test123@gmail.com']

# Find 10-digit number
phone = re.findall(r"\d{10}", text)
print("phone:", phone)
# OUTPUT: ['9876543210']


# -------------------------
# 8. QUANTIFIERS
# -------------------------

sample = "aaa abb aabbb"

print(re.findall(r"a+", sample))
# OUTPUT: ['aaa', 'a', 'aa']

print(re.findall(r"a*", sample))
# OUTPUT: many matches including empty strings

print(re.findall(r"a?", sample))
# OUTPUT: matches 0 or 1 'a'


# -------------------------
# 9. SPECIAL SYMBOLS
# -------------------------

# ^ → start of string
print(re.findall(r"^My", text))
# OUTPUT: ['My']

# $ → end of string
print(re.findall(r"com$", text))
# OUTPUT: ['com']

# . → any character
print(re.findall(r"t.st", text))
# OUTPUT: ['test']


# -------------------------
# 10. CHARACTER SETS
# -------------------------

print(re.findall(r"[aeiou]", "hello"))
# OUTPUT: ['e', 'o']

print(re.findall(r"[0-9]", text))
# OUTPUT: all digits

print(re.findall(r"[A-Z]", text))
# OUTPUT: ['M']


# -------------------------
# 11. NEGATION
# -------------------------

print(re.findall(r"[^0-9]", "a1b2"))
# OUTPUT: ['a', 'b']


# -------------------------
# 12. GROUPING
# -------------------------

match = re.search(r"(\d{10})", text)
print("group:", match.group(1))
# OUTPUT: 9876543210


# -------------------------
# 13. FLAGS
# -------------------------

print(re.findall(r"my", text, re.IGNORECASE))
# OUTPUT: ['My']


# -------------------------
# 🔥 FINAL NOTES
# -------------------------

# COMMON PATTERNS:
# \d → digit
# \w → word
# \s → space
# .  → any char
# ^  → start
# $  → end

# QUANTIFIERS:
# + → 1 or more
# * → 0 or more
# ? → 0 or 1
# {n} → exact n

# FUNCTIONS:
# match()   → start only
# search()  → anywhere
# findall() → list of matches
# sub()     → replace
# split()   → split string

# This covers almost all GATE + interview regex usage.