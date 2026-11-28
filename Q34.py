# Q34: Count occurrences of a word in a text file
with open("sample.txt", "w") as file:
    file.write("Python is easy. Python is useful.")

word = input("Enter word to count: ")
with open("sample.txt", "r") as file:
    words = file.read().lower().split()
print("Occurrences =", words.count(word.lower()))
