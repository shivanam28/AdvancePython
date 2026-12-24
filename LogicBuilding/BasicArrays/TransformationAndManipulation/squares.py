def create_squares(arr):
    squares = [i*i for i in arr]
    # squares = []
    # for i in arr:
    #     squares.append(i*i)

    return squares


arr = [2,3,4,5,6]
print(create_squares(arr))