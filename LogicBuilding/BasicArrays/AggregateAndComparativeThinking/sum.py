A = [2,3,6,7]
B = [5,6,8,9]

if len(A) == len(B):
    absum = [0] * len(A) #absum = []
    for i in range(len(A)):
        absum[i] = A[i] + B[i] #absum.append(A[i] + B[i])
    print(absum)
else:
    print("Differnt lengths array cannot be added!")
