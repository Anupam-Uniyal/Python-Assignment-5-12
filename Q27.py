# Q27: Display current file pointer using tell()
with open("pointer_demo.txt", "w+") as file:
    file.write("Python")
    print("Pointer after writing:", file.tell())
    file.seek(0)
    print(file.read(2))
    print("Pointer after reading 2 characters:", file.tell())
