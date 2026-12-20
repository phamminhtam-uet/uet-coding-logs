a, b = map(int, input().split())
tong = 0
for x in range(a, b + 1):
  if x < 2:
    continue
  for y in range(2, x // 2 + 1):
    if x % y == 0:
      break
    else:
      tong += x
print(tong)      