filename = "hamlet.txt"

try:
    with open(filename, encoding='utf-8') as f:
        text = f.read()

    text = text.lower()

    print(f"Occurrences of 'the': {text.count('the')}")
    print(f"Occurrences of 'the ': {text.count('the ')}")

except FileNotFoundError:
    print(f"Sorry, the file {filename} was not found.")