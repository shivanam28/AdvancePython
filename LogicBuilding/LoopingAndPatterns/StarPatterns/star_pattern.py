n = int(input("Enter the number of Stars: "))

# 1 - Single row of n stars
# for i in range(n):
#     print("*", end=" ")
"""
Output (n = 5):
* * * * * 
"""


# 2 - n x n square of stars
# for i in range(n):
#     for j in range(n):
#         print("*", end="")
#     print()
"""
Output (n = 5):
*****
*****
*****
*****
*****
"""


# 3 - Left-aligned increasing triangle
# for i in range(n):
#     for j in range(0, i + 1):
#         print("*", end="")
#     print()
"""
Output (n = 5):
*
**
***
****
*****
"""


# 4 - Right-aligned increasing triangle
# for i in range(1, n+1):
#     for j in range(n - i):
#         print(" ", end="")

#     for k in range(i):
#         print("*", end="")
#     print()
"""
Output (n = 5):
    *
   **
  ***
 ****
*****
"""


# 5 - Even-number star rows (starts with an empty line when i = 0)
# for i in range(n):
#     for j in range(i*2):
#         print("*", end="")
#     print()
"""
Output (n = 5):

**
****
******
********
"""


# 6 - Print Stars in Odd Numbers (1, 3, 5, 7, 9)
# for i in range(n):
#     for j in range(2*i+1):
#         print("*", end="")
#     print()
"""
Output (n = 5):
*
***
*****
*******
*********
"""


# 7 - Print a Centered Pyramid of Stars
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ", end="")
#     for k in range(2*i+1):
#         print("*", end="")
#     print()
"""
Output (n = 5):
    *
   ***
  *****
 *******
*********
"""


