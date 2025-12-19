content = ""
with open("sample.txt", "r") as file:
    for line in file:
        content += line

print(content)