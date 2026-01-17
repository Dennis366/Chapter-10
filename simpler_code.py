def replace_python(filename):
    with open(filename) as file:
        contents = file.read()

    print("Replacing 'Python' with 'C':\n")
    for line in contents.splitlines():
        print(line.replace("Python", "C"))


def read_file(filename):
    with open(filename) as file:
        contents = file.read()

    print("\nPrinting the entire file at once:\n")
    print(contents)

    print("\nPrinting each line using a loop:\n")
    for line in contents.splitlines():
        print(line)


filename = "learning_python.txt"

replace_python(filename)
read_file(filename)

