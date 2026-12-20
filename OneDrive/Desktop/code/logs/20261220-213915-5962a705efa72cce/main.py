s = input().split()
a = []
for x in s:
  a.append(int(x))
n = len(a)
for i in range(n):
  if a[i] % 2 != 0:
    for j in range(i + 1, n):
      if a[j] % 2 != 0:
        if a[i] > a[j]:
          tam = a[i]
          a[i] = a[j]
          a[j] = tam
for x in a:          
    print(x, end=" ")      