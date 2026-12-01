# 7. Take a 3-digit number and check if the sum of the first and last digit equals the middle digit.

num = int(input("Enter a 3-digit number: "))

if 100 <= num <= 999:
    first_num = num // 100
    second_num = (num // 10) % 10
    third_num = num % 10

    if first_num + third_num == second_num:
        print("The sum of the first and last digit is equal to the middle digit.")
    else:
        print("The sum of the first and last digit is not equal to the middle digit.")

else:
    print("Please enter a valid 3-digit number.")