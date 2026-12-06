def is_perfect_number(x:int) -> bool:
    # Add your code here
 perfect_number = 0
 for i in range(1, x // 2 + 1):
   if x % i == 0:
    perfect_number += i
 return perfect_number
 if x == perfect_number:
   print("True")
 else:
   print("False")
x = int(input())
print(is_perfect_number(x))