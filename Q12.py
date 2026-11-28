# Q12: Write five student names into a text file
names = ["Anupam", "Aman", "Riya", "Rahul", "Priya"]
with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\n")
print("Five names written to students.txt")
