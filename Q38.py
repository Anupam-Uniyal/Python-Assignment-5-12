# Q38: Convert lowercase letters to uppercase in another file
with open("lowercase.txt", "w") as file:
    file.write("python file handling")

with open("lowercase.txt", "r") as file:
    content = file.read()

with open("uppercase.txt", "w") as file:
    file.write(content.upper())
print("Converted text saved in uppercase.txt")
