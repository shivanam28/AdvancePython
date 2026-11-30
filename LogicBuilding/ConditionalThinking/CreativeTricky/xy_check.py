# 1. Take coordinates (x, y) and check if the point lies on the X-axis, Y-axis, or at the origin.

x = int(input("Enter x coordinate: "))
y = int(input("Enter y coordinate: "))

if x == 0 and y == 0:
    print("You're on the origin!")
elif x == 0:
    print("You're on the y axis!")
elif y == 0:
    print("You're on the x axis!")
else: 
    print("Point does not lie on either axis")