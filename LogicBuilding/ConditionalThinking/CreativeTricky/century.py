# 10. Take a year and print the corresponding century (e.g., “19th century”, “20th century”).

year = int(input("Enter a year: "))

if year <= 0: 
    print("Please enter a valid year greater than 0.")
else:
    if year % 100 == 0:
        century = year // 100
    else:
        century = (year//100) +1

    if 11 <= (century % 100) <= 13:
        suffix = "th"
    elif century % 10 == 1:
        suffix = "st"
    elif century % 10 == 2:
        suffix = "nd"
    elif century % 10 == 3:
        suffix = "rd"
    else:
        suffix = "th"

    print(f"The year {year} is in the {century}{suffix} century.")

