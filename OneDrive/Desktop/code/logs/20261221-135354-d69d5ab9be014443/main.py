a = float(input())
b = float(input())
nghiem = (-b) / a
if a == 0 and b == 0:
  print("Vo so nghiem")
elif a == 0 and b != 0:
  print("Vo nghiem")
else:
  print(f"{nghiem:.2f}")