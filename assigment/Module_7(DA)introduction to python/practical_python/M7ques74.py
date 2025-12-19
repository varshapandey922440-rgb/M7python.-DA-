n = 3
with open("sample.txt", "r") as file:
    for i in range(n):
        print(file.readline(), end="")