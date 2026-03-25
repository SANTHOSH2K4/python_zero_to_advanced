# =========================
# PYTHON LISTS — COMPLETE DEMO (WITH OUTPUTS)
# =========================

# Initial list
l = [1, 2, 3, 4]
print("Initial list:", l)
# OUTPUT: [1, 2, 3, 4]


# -------------------------
# 1. ADDING ELEMENTS
# -------------------------

l.append(5)   # adds single element at end
print("append(5):", l)
# OUTPUT: [1, 2, 3, 4, 5]

l.extend([6, 7])   # adds multiple elements
print("extend([6,7]):", l)
# OUTPUT: [1, 2, 3, 4, 5, 6, 7]

l.insert(1, 100)   # insert at index 1
print("insert(1,100):", l)
# OUTPUT: [1, 100, 2, 3, 4, 5, 6, 7]


# -------------------------
# 2. REMOVING ELEMENTS
# -------------------------

l.remove(2)   # removes first occurrence of value 2
print("remove(2):", l)
# OUTPUT: [1, 100, 3, 4, 5, 6, 7]

l.pop()   # removes last element
print("pop():", l)
# OUTPUT: [1, 100, 3, 4, 5, 6]

l.pop(1)   # removes element at index 1
print("pop(1):", l)
# OUTPUT: [1, 3, 4, 5, 6]


# -------------------------
# 3. SORTING & REVERSING
# -------------------------

l.sort()   # ascending sort (in-place)
print("sort():", l)
# OUTPUT: [1, 3, 4, 5, 6]

l.sort(reverse=True)   # descending sort
print("sort(reverse=True):", l)
# OUTPUT: [6, 5, 4, 3, 1]

l.reverse()   # reverses current list
print("reverse():", l)
# OUTPUT: [1, 3, 4, 5, 6]


# -------------------------
# 4. SEARCH & COUNT
# -------------------------

print("count(3):", l.count(3))
# OUTPUT: 1

print("index(4):", l.index(4))
# OUTPUT: 2


# -------------------------
# 5. BUILT-IN FUNCTIONS
# -------------------------

print("len(l):", len(l))
# OUTPUT: 5

print("max(l):", max(l))
# OUTPUT: 6

print("min(l):", min(l))
# OUTPUT: 1

print("sum(l):", sum(l))
# OUTPUT: 19


# -------------------------
# 6. SLICING (TRICKS)
# -------------------------

print("l[::-1]:", l[::-1])   # reverse using slicing
# OUTPUT: [6, 5, 4, 3, 1]

print("l[1:4]:", l[1:4])     # slicing
# OUTPUT: [3, 4, 5]


# -------------------------
# 7. SORTED (NEW LIST)
# -------------------------

new_sorted = sorted(l)   # does not modify original
print("sorted(l):", new_sorted)
# OUTPUT: [1, 3, 4, 5, 6]

print("original list:", l)
# OUTPUT: [1, 3, 4, 5, 6]


# -------------------------
# 8. LIST COMPREHENSION
# -------------------------

# square of even numbers
result = [x*x for x in l if x % 2 == 0]
print("list comprehension:", result)
# OUTPUT: [16, 36]


# -------------------------
# 9. MUTABILITY DEMO
# -------------------------

a = [1, 2, 3]
b = a

a[0] = 100   # modifying same object

print("Mutability check:", b)
# OUTPUT: [100, 2, 3]
# lists are MUTABLE → changes reflect


# -------------------------
# 10. EXTRA USEFUL TRICKS
# -------------------------

# Copy list (important to avoid reference issue)
copy_list = l.copy()
print("copy:", copy_list)
# OUTPUT: [1, 3, 4, 5, 6]

# Using list() constructor
copy2 = list(l)
print("copy2:", copy2)
# OUTPUT: [1, 3, 4, 5, 6]

# Nested list
nested = [[1, 2], [3, 4]]
print("nested:", nested)
# OUTPUT: [[1, 2], [3, 4]]

# Flatten (basic way)
flat = [item for sub in nested for item in sub]
print("flatten:", flat)
# OUTPUT: [1, 2, 3, 4]


# -------------------------
# 🔥 FINAL NOTES
# -------------------------

# Lists are MUTABLE:
# → can modify elements in-place

# append() → single element
# extend() → multiple elements
# insert() → at position

# remove() → by value
# pop() → by index

# sort() → modifies list
# sorted() → returns new list

# Very important for exams:
# → list comprehension
# → slicing
# → mutability behavior