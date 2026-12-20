arr = list(map(int, input().split()))
ans = 0
for x in set(arr):
  if x + 1 in arr:
    ans = max(ans, arr.count(x) + arr.count(x + 1))
print(ans)    