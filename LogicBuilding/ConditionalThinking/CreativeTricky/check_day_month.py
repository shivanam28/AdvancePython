# 3. Take day and month and check if it forms a valid calendar date (ignoring leap years).

day = int(input("Enter date: "))
month = int(input("Enter month: "))

if 0 < day <= 31 and month in [1,3,5,7,8,10,12]:
    print("Ialid day")
elif 0 < day <= 30 and month in [4,6,9,11]:
    print("Valid day")
elif 0 < day <= 28 and month == 2:
    print("Valid day")
else:
    print("Invalid day")