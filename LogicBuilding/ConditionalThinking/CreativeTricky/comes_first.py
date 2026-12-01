# 9. Take two dates (day and month) and determine which one comes first in the calendar.

day1 = int(input("Enter the first day (1-31): "))
month1 = int(input("Enter the first month (1-12): "))
day2 = int(input("Enter the second day (1-31): "))
month2 = int(input("Enter the second month (1-12): "))


if 1 <= month1 <= 12 and 1 <= month2 <= 12:
    if month1 < month2:
        print(f"first date in calendar: {day1}/{month1}")
    elif month1 > month2:
        print(f"first date in calendar: {day2}/{month2}")
    else:
        if 1 <= day1 <= 31 and 1 <= day2 <= 31:
            if day1 < day2:
                print(f"first date in calendar: {day1}/{month1}")
            elif day1 > day2:
                print(f"first date in calendar: {day2}/{month2}")   
            else:
                print("Both dates are the same.")
        else:
            print("Please enter valid days (1-31).")
else:
    print("Please enter valid months (1-12).")