n = 3
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print("".join(lines[-n:]))