a = int(input())
 while a <= 0:
   print("Nhap so nguyen duong")
b = 1
c = 1
vi_tri = 1
  while b < a:
    b, c = b, b + c
    vi_tri += 1
print(vi_tri, b)    