# Q10: Display file lines in reverse order
with open("sample.txt", "w") as file:
    file.write("First line\nSecond line\nThird line\n")

with open("sample.txt", "r") as file:
    lines = file.readlines()
for line in reversed(lines):
    print(line, end="")
