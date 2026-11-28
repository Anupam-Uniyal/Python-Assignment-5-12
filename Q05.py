# Q05: Read all lines using readlines()
with open("sample.txt", "w") as file:
    file.write("Apple\nBanana\nMango\n")

with open("sample.txt", "r") as file:
    lines = file.readlines()
    print(lines)
