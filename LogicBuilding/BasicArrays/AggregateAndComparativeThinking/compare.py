arr1 = [2,3,4,5,6]
arr2 = [2,3,4,5,6]

if len(arr1) == len(arr2):
    for i in range(len(arr1)):
        if arr1[i] != arr2[i]:
            print("They are not equal!")
            break
else:
    print("They are equal!")
