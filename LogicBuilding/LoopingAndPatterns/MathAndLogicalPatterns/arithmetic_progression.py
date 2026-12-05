# 9. Print first n terms of an arithmetic progression (a, d).

a =  int(input("Enter the first term: "))
n = int(input("Enter the number of terms: "))
d = int(input("Enter the common difference: "))

# for i in range(n):
#     print(a + i * d, end=" ")

for i in range(n):
    print(a, end=' ')
    a+=d

        