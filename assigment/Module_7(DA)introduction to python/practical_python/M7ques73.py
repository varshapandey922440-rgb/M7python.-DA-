with open("sample.txt","a")as file:
    file.write("this text is appended")

with open ("sample.txt","r")as file:
    print(file.read())