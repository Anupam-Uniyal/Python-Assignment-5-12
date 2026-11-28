# Q18: Write student details into a file
name = "Anupam Uniyal"
roll = 12
marks = 85
with open("student_details.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Roll Number: " + str(roll) + "\n")
    file.write("Marks: " + str(marks))
print("Student details saved.")
