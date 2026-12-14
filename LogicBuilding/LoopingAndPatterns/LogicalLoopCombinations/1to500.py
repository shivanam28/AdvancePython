n = 500
count = 0
for i in range(n):
    if i%7==0 and i%5!=0:
        print(i, end=", ")
        count+=1
    

print(f"\n Total Numbers divisible by 7 and not by 5: {count}")