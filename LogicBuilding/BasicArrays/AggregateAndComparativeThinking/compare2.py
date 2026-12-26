arr1 = [2,6,7,4]
arr2 = [2,7,4,5]

if len(arr1) == len(arr2):
    for i in range(len(arr1)):
        if arr1[i] not in arr2:
            print("They are not same!")
            break
else:
    print("They are same!")

# arr1 == arr2