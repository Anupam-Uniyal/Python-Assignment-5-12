# Q26: Demonstrate append and read mode (a+)
with open("aplus_demo.txt", "w") as file:
    file.write("Old line.\n")

with open("aplus_demo.txt", "a+") as file:
    file.write("New line.\n")
    file.seek(0)
    print(file.read())
