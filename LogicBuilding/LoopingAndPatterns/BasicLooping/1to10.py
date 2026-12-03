# 1. Print numbers from 1 to 10.
# for i in range(1, 11):
#     print(i)


# 2. Print all even and odd numbers between 1 and 100.
# for i in range(1, 101):
#     # print("Even numbers from 1 to 100 are:")
#     # if i % 2 == 0:
#     #     print(i)
#     # print("Odd numbers from 1 to 100 are:")
#     # if i % 2 != 0:
#     #     print(i)


# 4. Print numbers from 10 down to 1.
# for i in range(10, 0, -1):  
#     print(i)



# 5. Print the table of a given number (n × 1 to n × 10).
# num = int(input("Enter table number: "))
# for i in range(1, 11):
#     print(f"{num} X {i} = {num * i}")



# 6. Print the sum of first n natural numbers.
# n = int(input("Enter a number: "))
# sum = 0
# for i in range(1, n + 1):
#     sum += i
# print(f"The sum of first {n} natural numbers is: {sum}")



# 7. Print the sum of all even numbers up to n.
# n = int(input("Enter a number: "))
# for i in range(1, n+1):
#     if i % 2 == 0:
#         sum += i
# print(f"The sum of even numbers from 1 to {n} is: {sum}")



# 8. Print the sum of all odd numbers up to n.
# n = int(input("Enter a number: "))
# for i in range(1, n+1):
#     if i % 2!= 0:
#         sum += i
# print(f"The sum of odd numbers from 1 to {n} is: {sum}")



# 9. Print the factorial of a given number.
# n = int(input("Enter a number to calculate factorial: "))
# factorial = 1
# for i in range(1, n+1):
#     factorial *= i
# print(f"The factorial of {n} is: {factorial}")



# 10. Print the product of digits of a given number.
# n = int(input("Enter a number: "))
# product = 1
# while n > 0:
#     digit = n%10
#     product *= digit
#     n //= 10
# print(f"The product of digits in the given number is: {product}")