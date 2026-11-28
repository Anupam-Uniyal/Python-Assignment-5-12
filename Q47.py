# Q47: Check whether a path is a file or directory
import os

path = input("Enter a path: ")
if os.path.isfile(path):
    print("The path is a file.")
elif os.path.isdir(path):
    print("The path is a directory.")
else:
    print("The path does not exist.")
