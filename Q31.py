# Q31: Count vowels in a text file
with open("sample.txt", "w") as file:
    file.write("Python Programming")

with open("sample.txt", "r") as file:
    content = file.read().lower()
count = 0
for ch in content:
    if ch in "aeiou":
        count += 1
print("Vowels =", count)
