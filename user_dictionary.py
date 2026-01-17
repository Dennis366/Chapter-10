import json

filename = "user_info.json"

try:
    with open(filename) as f:
        user_info = json.load(f)
except FileNotFoundError:
    username = input("What is your username? ")
    email = input("What is your email address? ")
    age = input("What is your age? ")

    user_info = {
        "username": username,
        "email": email,
        "age": age
    }

    with open(filename, "w") as f:
        json.dump(user_info, f)
    print("Your information has been saved!")
else:
    print("I remember your information:")
    print(f"Username: {user_info['username']}")
    print(f"Email: {user_info['email']}")
    print(f"Age: {user_info['age']}")