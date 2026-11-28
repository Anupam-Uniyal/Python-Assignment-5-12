# Q48: Demonstrate os.path.exists() and getsize()
import os

file_name = "size_demo.txt"
with open(file_name, "w") as file:
    file.write("Checking file size.")

print("File exists:", os.path.exists(file_name))
if os.path.exists(file_name):
    print("File size:", os.path.getsize(file_name), "bytes")
