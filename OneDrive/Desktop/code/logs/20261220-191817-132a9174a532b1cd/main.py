arr = list(map(int, input().split()))
x = int(input())
so_cap = 0
n = len(arr)
  for i in range(n):
    if arr(i) + arr(i + 1) == x:
      so_cap += 1
print(so_cap)      