# Q03: Read first 10 characters from a file
with open("sample.txt", "w") as file:
    file.write("Python programming")

with open("sample.txt", "r") as file:
    print(file.read(10))
