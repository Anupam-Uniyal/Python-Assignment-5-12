# Q20: Store first 100 natural numbers in a file
with open("numbers.txt", "w") as file:
    for number in range(1, 101):
        file.write(str(number) + "\n")
print("Numbers saved.")
