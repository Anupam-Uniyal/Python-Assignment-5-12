# Q19: Store multiplication table in a text file
number = int(input("Enter a number: "))
with open("table.txt", "w") as file:
    for i in range(1, 11):
        file.write(str(number) + " x " + str(i) + " = " + str(number * i) + "\n")
print("Table saved in table.txt")
