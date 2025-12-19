s=input("enter main string:")
str=input("enter string to insert:")
def insert(s,str):
    middle=len(s)//2
    return s[:middle]+str+s[middle:]

print(insert(s,str))