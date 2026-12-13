def factorial(n: int) -> int:
    # Add your code here
   if n == 0:
     return 1
   luythua = 1  
   for i in range(1, n + 1):
     luythua *= i
   return luythua  
n = int(input())
print(factorial(n))