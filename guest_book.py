names = []

while True:
    name = input("Enter your name (or 'q' to quit): ")
    if name.lower() == 'q':
        break
    names.append(name)

with open("guest_book.txt", "w") as file:
    for name in names:
        file.write(name + "\n")