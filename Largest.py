a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=int(input("enter the thirs number:"))
if a==b and a==c:
    print("all three numbers are equal")
elif a>=b and a>=c:
    print("a is largest")
elif b>=a and b>=c:
    print("b is largest")
else:
    print("c is largest")            