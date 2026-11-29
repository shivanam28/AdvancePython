# 9. Take electricity units consumed and calculate the bill as per slabs (using if-else).

#I am using this standard 
# First 100 units (1–100): ₹5 per unit
# Next 100 units (101–200): ₹7 per unit
# Above 200 units (201+): ₹10 per unit

units = int(input("Enter your electricity units: "))

bill = 0
if units < 0:
    print("Enter Valid units!!")
elif units <= 100:
    bill = units * 5
elif units <= 200:
    # First 100 units at ₹5 + remaining units at ₹7
    bill = (100 * 5) + ((units - 100) * 7)
else:
    # First 100 at ₹5 + next 100 at ₹7 + remaining units at ₹10
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

if units >= 0:
    print("Total Bill:", bill)


