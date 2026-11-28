# Q04: Read a file line by line using readline()
with open("sample.txt", "w") as file:
    file.write("First line\nSecond line\nThird line")

with open("sample.txt", "r") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
