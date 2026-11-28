# Q23: Demonstrate append mode (a)
with open("append_demo.txt", "w") as file:
    file.write("First line.\n")
with open("append_demo.txt", "a") as file:
    file.write("Second line added using append mode.\n")
with open("append_demo.txt", "r") as file:
    print(file.read())
