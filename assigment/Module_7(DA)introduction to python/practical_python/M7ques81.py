data = ["Python\n", "File Handling\n", "List Writing\n"]

with open("output.txt", "w") as file:
    file.writelines(data)