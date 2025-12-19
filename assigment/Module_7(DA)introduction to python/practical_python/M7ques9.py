a=int(input("enter value of a:"))
b=int(input("enter value of b:"))
temp=0

temp=a #a overwrite
a=b #b overwrite
b=temp #temp overwrite

print("Value of a after swapping:",a)
print("Value of b after swapping:",b)

