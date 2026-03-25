# 1. Integer input
n = int(input("Enter an integer: "))

# 2. Float input
f = float(input("Enter a float: "))

# 3. String input
s = input("Enter a string: ")

# 4. Multiple integers in one line (list)
lst = list(map(int, input("Enter list of integers: ").split()))

# 5. Multiple strings in one line (list)
str_list = input("Enter words: ").split()

# 6. Tuple input
tup = tuple(map(int, input("Enter tuple values: ").split()))

# 7. Matrix input
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []
print("Enter matrix row by row:")

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)
    
# 8. Dictionary input (key:value format)
# Example input: a:1 b:2 c:3
d_input = input("Enter dictionary (key:value): ").split()

d = {}
for item in d_input:
    key, value = item.split(":")
    d[key] = int(value)

# Alternative dictionary input
n_dict = int(input("Enter number of key-value pairs: "))
d2 = {}

for _ in range(n_dict):
    key, value = input().split()
    d2[key] = int(value)

# ---------------- OUTPUT ----------------

print("\n----- OUTPUT -----")

print("Integer:", n)
print("Float:", f)
print("String:", s)

print("List of integers:", lst)
print("List of strings:", str_list)

print("Tuple:", tup)

print("Matrix:")
for row in matrix:
    print(row)

print("Dictionary (method 1):", d)
print("Dictionary (method 2):", d2)

# ----- OUTPUT -----
# Integer: 1
# Float: 3.14
# String: sandy
# List of integers: [1, 2, 3, 4, 5, 6]
# List of strings: ['nice', 'to', 'meet', 'you']
# Tuple: (3, 2, 1)
# Matrix:
# [1, 2]
# [3, 4]
# Dictionary (method 1): {'san': 1, 'kat': 2, 'roh': 3}
# Dictionary (method 2): {'san': 1, 'kat': 2, 'roh': 3}