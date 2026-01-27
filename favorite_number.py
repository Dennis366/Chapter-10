import json
import os

script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, "favorite_number.json")

favorite_number = int(input("What is your favorite number? "))

with open(file_path, "w") as f:
    json.dump(favorite_number, f)



