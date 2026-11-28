# Q08: Count total words in a text file
with open("sample.txt", "w") as file:
    file.write("Python is a simple programming language.")

with open("sample.txt", "r") as file:
    words = file.read().split()
print("Number of words =", len(words))
