# Q44: Delete an existing demo file using os module
import os

file_name = "delete_demo.txt"
with open(file_name, "w") as file:
    file.write("This is a temporary demonstration file.")

if os.path.exists(file_name):
    os.remove(file_name)
    print("Demo file deleted.")
else:
    print("File does not exist.")
