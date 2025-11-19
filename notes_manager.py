
# Project: Notes Manager
# Author: Atharv Asthana

def save_note(filename, text):
    with open(filename, "w") as f:
        f.write(text)
    return "Note saved!"

def read_note(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "File not found!"

print("Notes Manager by Atharv Asthana")
print(save_note("my_note.txt", "This is a test note."))
print(read_note("my_note.txt"))
