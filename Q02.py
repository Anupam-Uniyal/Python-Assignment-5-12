# Q02: Read entire contents using read()
with open("sample.txt", "w") as file:
    file.write("Python programming is easy to learn.")

with open("sample.txt", "r") as file:
    content = file.read()
    print(content)
