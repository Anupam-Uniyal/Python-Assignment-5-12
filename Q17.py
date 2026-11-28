# Q17: Copy contents from one text file to another
with open("source.txt", "w") as file:
    file.write("This is the source file.")

with open("source.txt", "r") as source:
    content = source.read()

with open("destination.txt", "w") as destination:
    destination.write(content)
print("File copied successfully.")
