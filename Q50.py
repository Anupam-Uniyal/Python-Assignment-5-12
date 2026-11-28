# Q50: Create, write, read, close and delete a text file
import os

file_name = "complete_file_demo.txt"
file = open(file_name, "w")
file.write("This is a complete file handling example.")
file.close()
print("File closed:", file.closed)

file = open(file_name, "r")
print("File content:", file.read())
file.close()

if os.path.exists(file_name):
    os.remove(file_name)
    print("File deleted successfully.")
