arr = [3,4,5,6,7]

odd, even = 0,0
for i in arr:
    if i%2==0:
        even+=1
    else:
        odd+=1

print("Even counts in array: ", even)
print("Odd counts in array: ", odd)