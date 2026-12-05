# 4. Find HCF (GCD) of two numbers using loops.
# 5. Find LCM of two numbers using loops.

a = int(input("Enter a number: "))
b = int(input("Enter another number: "))


# while(b != 0):
#         a, b = b, a%b  
# print("HCF of the two numbers is:", a)


# Brute force method to find HCF
# hcf = 1
# for i in range(1, min(a, b) + 1):
#     if a % i == 0 and b % i == 0:
#         hcf = i
# print("HCF:", hcf)



# x, y = a, b
# while y:
#     x, y = y, x % y
# lcm = (a * b) // x

# print("LCM:", lcm)


# Brute force method to find LCM
# lcm = max(a, b)
# while True:
#     if lcm % a == 0 and lcm % b == 0:
#         break
#     lcm += 1

# print("LCM:", lcm)