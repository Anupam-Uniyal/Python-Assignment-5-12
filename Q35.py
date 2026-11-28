# Q35: Search for a word in a file
with open("sample.txt", "w") as file:
    file.write("Python is a programming language.")

word = input("Enter word to search: ")
with open("sample.txt", "r") as file:
    content = file.read().lower().split()
if word.lower() in content:
    print("Word exists in file.")
else:
    print("Word does not exist in file.")
