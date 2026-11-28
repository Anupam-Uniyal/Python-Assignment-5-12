# Q49: Rename a text file and display its contents
import os

old_name = "before_rename.txt"
new_name = "after_rename.txt"
with open(old_name, "w") as file:
    file.write("This content is shown after renaming.")

if os.path.exists(new_name):
    os.remove(new_name)
os.rename(old_name, new_name)

with open(new_name, "r") as file:
    print(file.read())
