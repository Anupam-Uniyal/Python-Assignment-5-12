# Q01: Open an existing text file in read mode
file_name = "sample.txt"
with open(file_name, "w") as file:
    file.write("Welcome to Python file handling.\nThis is a sample file.")

with open(file_name, "r") as file:
    print(file.read())
