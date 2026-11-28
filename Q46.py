# Q46: Display all filenames in a specified directory
import os

directory_name = "."
print("Files and folders in current directory:")
for name in os.listdir(directory_name):
    print(name)
