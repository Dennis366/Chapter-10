import os

files = ["cats.txt", "dogs.txt"]
script_dir = os.path.dirname(__file__)  

for filename in files:
    path = os.path.join(script_dir, filename)  
    try:
        with open(path) as f:
            print(f"\nContents of {filename}:")
            print(f.read())
    except FileNotFoundError:
        print(f"Sorry, the file {filename} does not exist.")
