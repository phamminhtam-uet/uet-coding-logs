a = int(input())
while a <= 0:
   print("Nhap so nguyen duong")
   a = int(input())
b = 1
c = 2
vi_tri = 2
while c < a:
    b, c = c, b + c
    vi_tri += 1
if c == a:
  print(c, vi_tri + 1)
else:   
  print(b, vi_tri)    