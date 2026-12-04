n = int(input("Enter a number: "))
for i in range(2, n):
    if n % i == 0:
        print("The number is not a prime number.")
        break
    else:
        print("The number is a prime number.")
        break



# print("Prime numbers between 1 and 100 are:")
# for i in range(1, 101):
#     is_prime = True
#     for j in range(2, i):
#         if i % j == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(i, " " )
