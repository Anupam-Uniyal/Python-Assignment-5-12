# Q45: Create a new directory using os module
import os

directory_name = "python_demo_directory"
if not os.path.exists(directory_name):
    os.mkdir(directory_name)
    print("Directory created.")
else:
    print("Directory already exists.")
