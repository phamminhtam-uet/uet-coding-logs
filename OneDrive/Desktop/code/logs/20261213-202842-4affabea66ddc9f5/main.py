nums = list(map(int, input().split()))
tong = 0
set = []
for x in nums:
  tong += x
  set.append(x)
print(tong)  