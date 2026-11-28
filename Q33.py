# Q33: Count digits and special characters in a file
with open("sample.txt", "w") as file:
    file.write("Python123 @2026!")

with open("sample.txt", "r") as file:
    content = file.read()
digits = special = 0
for ch in content:
    if ch.isdigit():
        digits += 1
    elif not ch.isalpha() and not ch.isspace():
        special += 1
print("Digits =", digits)
print("Special characters =", special)
