filename = "learning_python.txt"

print("Printing the entire file at once:\n")
with open(filename) as file:
    contents = file.read()
    print(contents)

print("\nPrinting each line using a loop:\n")
with open(filename) as file:
    lines = file.readlines()

for line in lines:
    print(line.strip())