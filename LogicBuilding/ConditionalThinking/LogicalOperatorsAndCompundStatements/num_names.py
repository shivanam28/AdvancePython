# 7. Take a single digit (0–9) and print its word form ("Zero" to "Nine").

num = int(input("Enter a number (0-9): "))

if num == 0:
    print("Zero")
elif num == 1:
    print("One")
elif num == 2:
    print("Two")
elif num == 3:
    print("Three")
elif num == 4:
    print("Four")
elif num == 5:
    print("Five")
elif num == 6:
    print("Six")
elif num == 7:
    print("Seven")
elif num == 8:
    print("Eight")
elif num == 9:
    print("Nine")
else: 
    print("Enter Valid Number.")


# words = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]

# if 0 <= digit <= 9:
#     print(words[digit])
# else:
#     print("Invalid input! Please enter a digit between 0 and 9.")