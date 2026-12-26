A = [2,3,6,7]
B = [5,6,8,9]

if len(A) == len(B):
    product = []
    for i in range(len(A)):
        product.append(A[i] * B[i])
    print(product)
else:
    print("Differnt length arrays cant be multiplied!")