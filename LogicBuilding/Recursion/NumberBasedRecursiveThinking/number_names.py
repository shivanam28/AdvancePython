Words = ["Zero", "one", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]

def number_name(n):
    if n < 0:
        print("minus", end=" ")
        n = abs(n)

    def helper(n):
        if n < 10:
            print(Words[n], end=" ")
            return

        helper(n//10)
        print(Words[n%10], end=" ")
    helper(n)
    

print("3869: ",end="")
number_name(3869)


