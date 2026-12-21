a = int(input())
b = 1
c = 1
vi_tri = 1
  while b  < a and a > 0:
    b, c = b, b + c
    vi_tri += 1
print(vi_tri, b)    