files = ["cats.txt", "dogs.txt"]

for filename in files:
    try:
        with open(filename) as f:
            print(f"\nContents of {filename}:")
            print(f.read())
    except FileNotFoundError:
        pass