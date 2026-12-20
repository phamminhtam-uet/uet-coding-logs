a, b = map(int, input().split())
tong = 0
for x in range(a, b + 1):
  if x < 2:
    continue
  la_snt = True  
  for y in range(2, x):
    if x % y == 0:
      la_snt = False
      break
  if la_snt == True:  
      tong += x
print(tong)      