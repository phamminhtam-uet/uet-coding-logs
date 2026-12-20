arr = list(map(int, input().split()))
x = int(input())
so_cap = 0
n = len(arr)
for i in range(n):
  for j in range(i + 1, n):
    if arr[i] + arr[j] == x:
      so_cap += 1
print(so_cap)      