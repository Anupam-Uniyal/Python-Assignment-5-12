# Q29: Read file from a specified pointer position
with open("position_demo.txt", "w") as file:
    file.write("ABCDEFGHIJ")

with open("position_demo.txt", "r") as file:
    file.seek(4)
    print(file.read())
