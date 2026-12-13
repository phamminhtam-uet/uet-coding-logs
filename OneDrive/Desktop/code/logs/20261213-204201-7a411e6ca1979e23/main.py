t = tuple(map(int, input().split()))
k = int(input())
if len(t) > 0:
  k = k % len(t)
  dap_an = t[k:] + t[:k]
print(dap_an)  