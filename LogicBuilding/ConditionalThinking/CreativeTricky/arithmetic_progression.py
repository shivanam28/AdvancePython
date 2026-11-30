# 5. Take three numbers and check if they are in arithmetic progression.

a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))
c = int(input("Enter number 3: "))

nums = sorted([a,b,c])
if nums[1] - nums[0] == nums[2] - nums[1]:
    print("They are in Arithmetic Progression!")
else:
    print("They are not in Arithmetic Progression!")