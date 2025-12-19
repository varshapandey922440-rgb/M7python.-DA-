string=input("enter a word:")

if len(string)%4==0:
    print(string[::-1])
else:
    print(string)