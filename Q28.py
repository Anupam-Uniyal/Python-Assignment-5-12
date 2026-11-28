# Q28: Change file pointer using seek()
with open("seek_demo.txt", "w+") as file:
    file.write("Python Programming")
    file.seek(7)
    print("Text from position 7:", file.read())
