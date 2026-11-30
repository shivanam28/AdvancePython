# 2. Take three numbers and check if they can form a Pythagorean triplet.

a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

nums = sorted([a,b,c])

if nums[0] > 0 and (nums[0]**2 + nums[1]**2 == nums[2]**2):
    print("Pythagorean Triplet")
else:
    print("Not a Pythagorean Triplet")
