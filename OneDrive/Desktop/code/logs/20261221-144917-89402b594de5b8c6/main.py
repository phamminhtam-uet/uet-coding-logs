def classifyNumber(n):
    # add your code here  
  tong_uoc = 0
  for i in range(1, n // 2 + 1):
    if n % i == 0:
      tong_uoc += i
  if tong_uoc == n:
    return 0
  elif tong_uoc > n:
    return 1
  else:
    return -1
    
n = int(input())
while n <= 0:
  n = int(input())
print(classifyNumber(n))