# 6. Take three numbers and check if they are in geometric progression.


# Geometric Progression (GP) Formulas
# Sequence: a, a*r, a*(r^2), a*(r^3), ...
# Check if 3 numbers (x, y, z) are in GP:
# (y ** 2) == (x * z)

a = int(input("Enter number 1:"))
b = int(input("Enter number 2:"))
c = int(input("Enter number 3:"))

nums = sorted([a,b,c])

if nums[1]**2 == nums[0]*nums[2]:
    print("They are in Geometric Progression!")
else:
    print("They are not in Geometric Progression!")