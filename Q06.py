# Q06: Count total characters in a text file
with open("sample.txt", "w") as file:
    file.write("Python file handling")

with open("sample.txt", "r") as file:
    content = file.read()
print("Characters =", len(content))
