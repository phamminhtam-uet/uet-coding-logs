def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  n = len(a)
  for i in range(n):
    for j in range(i, n):
      if a[i] != a[j] and b[i] == b[j]:
        return False
       if a[i] == a[j] and b[i] 1= b[j]:
        return False
  return True      
a, b = input().split()
print(is_isomorphic(a, b))