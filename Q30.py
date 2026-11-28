# Q30: Demonstrate close() and check closed status
file = open("close_demo.txt", "w")
file.write("Demonstrating close method.")
file.close()
print("Is file closed?", file.closed)
