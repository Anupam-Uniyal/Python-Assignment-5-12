# Q07: Count total lines in a text file
with open("sample.txt", "w") as file:
    file.write("First line\nSecond line\nThird line\n")

with open("sample.txt", "r") as file:
    lines = file.readlines()
print("Number of lines =", len(lines))
