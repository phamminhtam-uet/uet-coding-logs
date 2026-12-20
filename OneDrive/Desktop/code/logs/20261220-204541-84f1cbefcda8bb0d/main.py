n = input().split()
k = int(input())
tong = 0
for x in n:
  if len(x) == k:
    tong += int(x)
print(tong)    