# Q25: Demonstrate write and read mode (w+)
with open("wplus_demo.txt", "w+") as file:
    file.write("Learning Python")
    file.seek(0)
    print(file.read())
