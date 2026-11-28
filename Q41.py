# Q41: Check whether a specified file exists
import os

file_name = "sample.txt"
if os.path.exists(file_name):
    print("File exists.")
else:
    print("File does not exist.")
