nums = list(map(int, input().split()))
dap_an = {
    'positives' : 0,
    'negatives' : 0,
    'zeros' : 0
}  
for i in nums:
  if i > 0:
    dap_an['positives'] += 1
  elif i < 0:
    dap_an['negatives'] += 1
  else:
    dap_an['zeros'] += 1
print(dap_an)  