# =========================
# MUTABILITY IN PYTHON — COMPLETE DEMO (WITH TUPLE TEST)
# =========================

# RULE:
# - Mutable objects → can be changed in-place (same memory, changes reflect)
# - Immutable objects → cannot be changed; reassignment creates a new object


# =========================
# 1. INTEGER (IMMUTABLE)
# =========================
a = 10
b = a

a = 20   # new object created

print("Integer:", b)
# OUTPUT: 10
# integers are IMMUTABLE → cannot modify in-place


# =========================
# 2. STRING (IMMUTABLE)
# =========================
a = "santhosh"
b = a

# a[0] = "S" ❌ ERROR → strings do not support item assignment

a = "santhosh kumar"   # new object

print("String:", b)
# OUTPUT: santhosh


# =========================
# 3. TUPLE (IMMUTABLE)
# =========================
a = (1, 2, 3)
b = a

# Trying to mutate tuple
try:
    a[0] = 100   # ❌ ERROR → tuple does not support item assignment
except TypeError as e:
    print("Tuple mutation error:", e)

a = (4, 5, 6)   # new tuple object

print("Tuple:", b)

# OUTPUT: (1, 2, 3)
# tuples are IMMUTABLE → cannot change elements


# =========================
# 4. LIST (MUTABLE)
# =========================
a = [1, 2, 3]
b = a

a[0] = 100   # ✅ in-place modification

print("List:", b)
# OUTPUT: [100, 2, 3]


# =========================
# 5. DICTIONARY (MUTABLE)
# =========================
a = {"name": "santhosh"}
b = a

a["name"] = "kumar"   # ✅ in-place modification

print("Dictionary:", b)
# OUTPUT: {'name': 'kumar'}


# =========================
# 6. SET (MUTABLE)
# =========================
a = {1, 2, 3}
b = a

a.add(4)   # ✅ in-place modification

print("Set:", b)
# OUTPUT: {1, 2, 3, 4}


# =========================
# 🔥 FINAL SUMMARY
# =========================

# IMMUTABLE TYPES:
# int, float, str, tuple, bool
# → a[index] = value ❌ not allowed
# → only reassignment creates new object

# MUTABLE TYPES:
# list, dict, set
# → a[index] = value / add() / update() ✅ allowed
# → same object is modified


# =========================
# ⚠️ CORE IDEA
# =========================

# Reassignment:
# a = new_value → NEW object

# Mutation:
# a[index] = value → SAME object modified (only for mutable types)