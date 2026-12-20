n = int(input())
t = int(input())
thang = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if 1 <= t <= 12 and 1 <= n <= thang[t - 1]:
  print(sum(thang[:t - 1]) + n)
else:
  print("invalid")
