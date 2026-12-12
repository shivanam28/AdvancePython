n = int(input("Enter the number of Rows: "))

# 8 - Print Stars and Spaces Alternating (Stars and Blank Spaces 'b')
# for i in range(n):
#     for j in range(n - i - 1):
#         print("b", end="")
#     for k in range(2 * i + 1):
#         if k % 2 == 0:
#             print("*", end="")
#         else:
#             print("b", end="")
#     print()
"""
Output (n = 5):
bbbb*
bbb*b*
bb*b*b*
b*b*b*b*
*b*b*b*b*
"""


# 9 - Print Numbers in an Increasing Sequence (1, 12, 123, 1234, 12345)
# for i in range(n):
#     for j in range(i+1):
#         print(j+1, end="")
#     print()
"""
Output (n = 5):
1
12
123
1234
12345
"""


# 10 - Print Repeated Numbers per Row (Same Number Repeated)
# for i in range(n):
#     for j in range(i+1):
#         print(i+1, end="")
#     print()
"""
Output (n = 5):
1
22
333
4444
55555
"""


# 11 - Print Continuous Increasing Numbers (Floyd's Triangle)
# count = 1
# for i in range(n):
#     for j in range(i+1):
#         print(count, end=" ")
#         count+=1
#     print()
"""
Output (n = 5):
1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15 
"""


# 12 - Print Continuous Single-Digit Numbers (Wraps from 9 to 0)
# count = 1
# for i in range(n):
#     for j in range(i+1):
#         print(count, end=" ")
#         count = 0 if count >=9 else count+1
#     print()
"""
Output (n = 5):
1 
2 3 
4 5 6 
7 8 9 0 
1 2 3 4 5 
"""


# 13 - Continuous Alternating 1s and 0s across the Triangle
# count=1
# for i in range(n):
#     for j in range(i+1):
#        print(count, end=" ")
#        count = 0 if count==1 else 1 
#     print()
"""
Output (n = 5):
1 
0 1 
0 1 0 
1 0 1 0 
1 0 1 0 1 
"""


# 14 - Print Alternating 1s and 0s Based on Row and Column Index ((i + j) % 2)
# for i in range(n):
#     for j in range(i + 1):
#         if (i + j) % 2 == 0:
#             print(1, end=" ")
#         else:
#             print(0, end=" ")
#     print()
"""
Output (n = 5):
1 
0 1 
1 0 1 
0 1 0 1 
1 0 1 0 1 
"""

# 21 - Centered Palindromic Number Pyramid (Ascending then Descending)
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ", end="")
# 
#     count = 1
#     for k in range(i+1):
#         print(count, end="")
#         count+=1
# 
#     count-=1
#     for l in range(i):
#         count-=1
#         print(count, end="")
#     print()
"""
Output (n = 5):
    1
   121
  12321
 1234321
123454321
"""


# 25 - Centered Palindromic Number Pyramid (Descending from n then Ascending)
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ", end="")
#     count = n
#     for k in range(i+1):
#         print(count, end="")
#         count-=1
#     count+=1
#     for l in range(i):
#         count+=1
#         print(count, end="")
#     print()
"""
Output (n = 5):
    5
   545
  54345
 5432345
543212345
"""