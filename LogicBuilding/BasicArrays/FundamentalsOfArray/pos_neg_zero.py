arr = [3,6,-8,0,6,-1]

pos, neg, zero = 0, 0, 0

for i in arr:
    if i > 0:
        pos+=1
    elif i < 0:
        neg+=1
    else:
        zero+=1


print("Counts!")
print("Postive Elements in Array -", pos)
print("Negative Elements in Array -", neg)
print("Elemets are Zero -", zero)