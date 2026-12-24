def replace_with_0(arr):
    arr = [0 if i<0 else i for i in arr]
    # for i in range(len(arr)):
    #     if arr[i] < 0:
    #         arr[i] = 0
        
    return arr

arr = [3,4,2,5, -3, -4]
print(replace_with_0(arr))
