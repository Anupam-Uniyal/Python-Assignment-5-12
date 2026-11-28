# Q40: Merge two text files into a third file
with open("first.txt", "w") as file:
    file.write("Content of first file.\n")
with open("second.txt", "w") as file:
    file.write("Content of second file.\n")

with open("first.txt", "r") as file:
    first_content = file.read()
with open("second.txt", "r") as file:
    second_content = file.read()

with open("merged.txt", "w") as file:
    file.write(first_content)
    file.write(second_content)
print("Files merged into merged.txt")
