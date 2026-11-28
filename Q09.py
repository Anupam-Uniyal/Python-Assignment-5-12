# Q09: Display lines containing a particular word
with open("sample.txt", "w") as file:
    file.write("Python is useful.\nJava is popular.\nPython is beginner friendly.\n")

word = input("Enter word to search: ")
with open("sample.txt", "r") as file:
    for line in file:
        if word.lower() in line.lower():
            print(line, end="")
