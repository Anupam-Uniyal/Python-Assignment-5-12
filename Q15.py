# Q15: Append text to an existing file
with open("notes.txt", "w") as file:
    file.write("This is the first line.\n")

extra_text = input("Enter text to append: ")
with open("notes.txt", "a") as file:
    file.write(extra_text + "\n")
print("Text appended.")
