import json
import os

script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, "favorite_number.json")

with open(file_path) as f:
    favorite_number = json.load(f)

print(f"I know your favorite number! It’s {favorite_number}.")


