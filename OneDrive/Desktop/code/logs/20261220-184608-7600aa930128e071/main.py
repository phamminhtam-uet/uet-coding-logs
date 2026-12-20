def count_occurrences(arr, x):
   lan = 0
   for i in arr:
     if i == x:
       lan += 1
   return lan    
arr = list(map(int, input().split()))
x = int(input())
print(count_occurrences(arr, x))