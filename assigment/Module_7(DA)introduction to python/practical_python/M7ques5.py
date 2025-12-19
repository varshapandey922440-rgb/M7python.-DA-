n=int(input("Enter first number:"))
m=int(input("Enter second number:"))
fac=1
i=1
while i<=n:
    fac=fac*i
    i+=1
print("Factorial of ",n,"is",fac)

while i<=m:
    fac*=i
    i+=1
print("Factorial of ",m,"is",fac)