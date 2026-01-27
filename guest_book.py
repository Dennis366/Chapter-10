import os

names = []

while True:
    name = input("Enter your name (or 'q' to quit): ")
    if name.lower() == 'q':
        break
    names.append(name)

script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, "guest_book.txt")

with open(file_path, "w") as file:
    for name in names:
        file.write(name + "\n")

print(f"\nAll names saved to {file_path}")
