# Q21: Demonstrate read mode (r)
with open("read_demo.txt", "w") as file:
    file.write("Reading a file in read mode.")

with open("read_demo.txt", "r") as file:
    print(file.read())
