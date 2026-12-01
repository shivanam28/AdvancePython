# 8. Take an integer (1–9999) and check if the sum of its digits is greater than the product of its digits.

num = int(input("Enter a number within this range (1-9999): "))
summ = 0
product = 1

if 1 <= num <= 9999:
    summ += num % 10
    product *= num % 10
    num = num // 10

    if num > 0:
        summ += num % 10
        product *= num % 10
        num = num // 10

    if num > 0:
        summ += num % 10
        product *= num % 10
        num = num // 10

    if num > 0:
        summ += num % 10
        product *= num % 10
        num = num // 10

    if summ > product:
        print("The sum of the digits is greater than the product of the digits.")
    else:
        print("The sum of the digits is not greater than the product of the digits.")
else:
    print("Please enter a valid number within the range (1-9999).")