import math
pi = 3.141
def Cube(edge):
    volume = edge**3
    SA = (edge**2)*6
    print(f"The Surface Area of a your cube is {SA} while the volume is {volume}")
def Sphere(radius):
    volume = (4/3)*3.141592*radius**3
    SA = 4*3.141592*radius**2
    print(f"The Surface Area of a your shpere is {SA} while the volume is {volume}")
def Cone(radius,height):
    volume = 1/3*3.141*radius**2*height
    SA = pi*radius**2 + pi*radius * math.sqrt(radius**2 + height**2)
    print(f"The Surface Area of a your cone is {SA} while the volume is {volume}")
def Cylinder(radius,height):
    r = radius
    h = height
    volume = pi*radius**2*height
    SA = 2*pi*r*(r+h)
    print(f"The Surface Area of a your cylinder is {SA} while the volume is {volume}")
def cuboid():
    L = int(input("Enter the length of your cuboid"))
    W = int(input("Enter the width of your cuboid"))
    H = int(input("Enter the hidth of your cuboid"))
    A = L*W*H
    SA = 2*(L*W+L*H+W*H)
    print(f"The Surface Area of a your cuboid is {SA} while the volume is {A}")
def TP():
    B = int(input("Enter the base of the triangle at the front of your prizm: "))
    H = int(input("Enter the height of the triangle at the front of your prizm: "))
    PH = int(input("Enter the prizm height:"))
    SA = (b * h) + (L * (math.sqrt(b**2 + h**2) + s2 + s3))
    A = (1/2*(B*H))*PH
    print(f"The Surface Area of a your cuboid is {SA} while the volume is {A}")
x = input("What Shape do you want?\n1.Cube\n2.Sphere\n3.Cone\n4.Cylinder\n5.Cuboid\n6.Triangular Prizm\nYou: ")
if x == "1":
    y = int(input("Enter the length of an edge for your cube?\nYou: "))
    Cube(y)

elif x == "2":
    y = int(input("Enter the length of the radius or your sphere \nYou: "))
    Sphere(y)
elif x == "3":
    w = int(input("Enter the radius of the cone.\nYou:"))
    z = int(input("Enter the height of the cone.\nYou: "))
    Cone(w,z)
elif x == "4":
    w = int(input("Enter the radius of the cylinder.\nYou:"))
    z = int(input("Enter the height of the cylinder.\nYou: "))
    Cylinder(w,z)
elif x == "5":
    cuboid()
elif x == "6":
    TP()
