a, b, c = map(int, input().split())
if a == 0 or b == 0 or c == 0:
  print("Khong phai tam giac")
elif a == b == c:
  print("Tam giac deu")
elif a == b or a == c or b == c:
  print("Tam giac can")
elif a + b > c and a + c > b and b + c > a:
  print("Tam giac thuong")
else:
  print("Khong phai tam giac")