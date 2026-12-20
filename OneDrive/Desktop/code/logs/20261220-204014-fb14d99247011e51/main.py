arr = list(map(int, input().split()))
ans = 0
for x in set(arr):
  c = arr.count(x)
  if c < x:
    ans += c
  else:
    ans += c - x
print(ans)    