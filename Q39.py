# Q39: Write file contents into another file in reverse character order
with open("original.txt", "w") as file:
    file.write("Python")

with open("original.txt", "r") as file:
    content = file.read()

with open("reversed.txt", "w") as file:
    file.write(content[::-1])
print("Reversed content saved.")
