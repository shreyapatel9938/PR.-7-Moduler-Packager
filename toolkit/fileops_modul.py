import os

# 1.Create a new file
def create_file(name):
    try:
        with open(name,"a"):
            pass
        return "File created successfully!"
    except OSError:
        return "Error: Unable to create file!"

# 2.Write to a file
def write_file(name,data):
    with open(name, "w") as f:
        f.write(data)
        return "Data written successfully!"

# 3. Read from a file

def read_file(name):
    try:
        with open(name, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "Error: File not found!"

# 4. Appened to a file
def append_file(name,data):
    with open(name, "a") as f:
        f.write(data + "\n")
    return "Data appended successfully!"