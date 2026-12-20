a, b = map(int, input().split())
tong = 0
for x in range(a, b + 1):
  for y in range(2, x // 1 + 1):
    if x % y == 0:
      tong += 0
    else:
      tong += x
print(tong)      