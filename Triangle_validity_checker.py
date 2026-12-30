side1=int(input("enter first side of triangle:"))
side2=int(input("enter second side of triangle:"))
side3=int(input("enter third side of triangle:"))
if side1 >=0 and side2>=0 and side3>=0:
    if side1+ side2> side3 or side2+ side3> side1 or side1+ side3> side2:
        print("triangle is valid")
    else:
        print("triangle is not valid")
else:
    print("enter valid sides of triangle")