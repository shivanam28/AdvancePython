def only_even(arr):
    even_only = [i for i in arr if i%2==0]
    # even_only = []
    # for i in arr:
    #     if i % 2 == 0:
    #         even_only.append(i)
   
    return even_only

arr = [2,3,4,5,6]
print(only_even(arr))