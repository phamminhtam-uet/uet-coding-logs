def tim_phan_tu(arr):
  so_lan = 0
  so = 0
  for x in arr:
    if arr.count(x) > so_lan:
      so_lan = arr.count(x)
      so = x
  print(so, "xuat hien nhieu nhat, som nhat,", so_lan, "lan")    
arr = list(map(int, input().split()))
tim_phan_tu(arr)