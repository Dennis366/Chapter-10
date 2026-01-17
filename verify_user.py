import json

filename = "username.json"

def get_new_username():
    username = input("What is your username? ")
    with open(filename, "w") as f:
        json.dump(username, f)
    return username

def greet_user():
    try:
        with open(filename) as f:
            username = json.load(f)
    except FileNotFoundError:
        username = get_new_username()
        print(f"We'll remember you when you come back, {username}!")
    else:
        correct = input(f"Are you {username}? (yes/no) ").lower()
        if correct == "yes":
            print(f"Welcome back, {username}!")
        else:
            username = get_new_username()
            print(f"We'll remember you when you come back, {username}!")

greet_user()