# Q24: Demonstrate read and write mode (r+)
with open("rplus_demo.txt", "w") as file:
    file.write("Hello Python")

with open("rplus_demo.txt", "r+") as file:
    print("Before:", file.read())
    file.seek(0)
    file.write("Hi")
    file.seek(0)
    print("After:", file.read())
