# Q43: Rename an existing file using os module
import os

old_name = "old_demo.txt"
new_name = "new_demo.txt"
with open(old_name, "w") as file:
    file.write("This file will be renamed.")

if os.path.exists(new_name):
    os.remove(new_name)
os.rename(old_name, new_name)
print("Renamed file to", new_name)
