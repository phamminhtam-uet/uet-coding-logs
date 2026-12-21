a = int(input())
while a <= 0:
   print("Nhap so nguyen duong")
   a = int(input())
b = 1
c = 1
vi_tri = 2
while c <= a:
    b, c = c, b + c
    vi_tri += 1
print(c, vi_tri)    