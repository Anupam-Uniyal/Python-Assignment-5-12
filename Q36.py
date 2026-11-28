# Q36: Find longest word in a text file
with open("sample.txt", "w") as file:
    file.write("Python programming is interesting and useful.")

with open("sample.txt", "r") as file:
    words = file.read().split()
if words:
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    print("Longest word =", longest)
