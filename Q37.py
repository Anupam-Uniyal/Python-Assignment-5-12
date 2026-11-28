# Q37: Display lines starting with a particular character
with open("sample.txt", "w") as file:
    file.write("Apple is red.\nBanana is yellow.\nAvocado is green.\n")

character = input("Enter starting character: ")
with open("sample.txt", "r") as file:
    for line in file:
        if line.startswith(character):
            print(line, end="")
