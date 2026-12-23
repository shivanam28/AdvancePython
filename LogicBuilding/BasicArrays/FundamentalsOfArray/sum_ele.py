arr = [4,5,2,7,6]
sum = 0

for i in arr:
    sum+= i
print("Sum: ",sum)
avg = sum/len(arr) if arr else 0
print("Average: ", avg)