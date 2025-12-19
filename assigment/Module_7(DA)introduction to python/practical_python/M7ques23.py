s=input("enter a string :")
def first_last_two(s):
    if len(s)<2:
        return""
    else:
        return s[:2]+s[-2:]
    
print(first_last_two(s))