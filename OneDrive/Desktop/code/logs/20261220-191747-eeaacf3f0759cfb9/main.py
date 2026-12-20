arr = list(map(int, input().split()))
x = int(input())
so_cap = 0
  for i in range(len(arr)):
    if arr(i) + arr(i + 1) == x:
      so_cap += 1
print(so_cap)      