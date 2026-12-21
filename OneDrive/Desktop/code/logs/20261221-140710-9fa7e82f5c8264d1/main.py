a = int(input())
while a <= 0:
   print("Nhap so nguyen duong")
   a = int(input())
b = 1
c = 2
vi_tri = 2
while b < a:
    b, c = c, b + c
    vi_tri += 1
print(b, vi_tri)    