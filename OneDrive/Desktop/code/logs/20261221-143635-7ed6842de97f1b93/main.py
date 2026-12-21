def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  n = len(a)
  for i in range(n):
    for j in range(n):
      if a[i] == a[j + 1] and b[i] != b[j + 1]:
        return False
  return True      
a, b = input().split()
print(is_isomorphic(a, b))