a = list(map(int, input().split()))
tong = 0
for i in range(len(a) - 1):
  if a[0] or a[len(a) - 1]:
    tong += 0
  if a[i] > a[i - 1] and a[i + 1]:
    tong += a[i]
print(tong)    