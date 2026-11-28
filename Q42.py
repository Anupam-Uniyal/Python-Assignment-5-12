# Q42: Display file name and available information
import os

file_name = "file_info.txt"
with open(file_name, "w") as file:
    file.write("Sample information.")

print("File name:", os.path.basename(file_name))
print("Absolute path:", os.path.abspath(file_name))
print("File size:", os.path.getsize(file_name), "bytes")
print("Exists:", os.path.exists(file_name))
