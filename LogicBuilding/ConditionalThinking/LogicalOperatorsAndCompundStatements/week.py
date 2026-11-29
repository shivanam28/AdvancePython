# 8. Take a weekday number (1–7) and determine if it is a weekday or weekend.

day = int(input("Enter a day number(1-7): "))

if 1 <= day <= 5:
    print("It's a Week day!")
elif 6 <= day <= 7:
    print("Its a week end!")
else: 
    print("Enter Number In Range.")