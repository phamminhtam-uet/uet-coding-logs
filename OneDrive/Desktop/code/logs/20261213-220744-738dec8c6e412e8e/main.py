day = list(map(int, input().split()))
tang = 0
giam = 0
for i in range(len(day) - 1):
  if day[i] <= day[i + 1]:
    tang += 1
  if day[i] >= day[i + 1]:
    giam += 1
if tang == len(day) - 1:
  print('Tang')
if giam == len(day) - 1:
  print("Giam")
else:
  print("Vo danh")