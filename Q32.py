# Q32: Count uppercase and lowercase letters in a file
with open("sample.txt", "w") as file:
    file.write("Python PROGRAMMING")

with open("sample.txt", "r") as file:
    content = file.read()
upper = lower = 0
for ch in content:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase =", upper)
print("Lowercase =", lower)
