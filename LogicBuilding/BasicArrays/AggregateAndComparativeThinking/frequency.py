numbers = [3,4,2,3,4,4,3,2,5]

freq = {}

for i in numbers:
    if i in freq:
        freq[i] +=1
    else:
        freq[i] = 1

# for i in numbers:
#     freq[i] = freq.get(i, 0) + 1
print(freq)

for i, count in freq.items():
    if count > 1:
        print(i, end = ' ')


