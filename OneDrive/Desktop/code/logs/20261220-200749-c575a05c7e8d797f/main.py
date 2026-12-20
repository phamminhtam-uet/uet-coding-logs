s = input().replace("[", " ").replace(",", " ").replace("]", " ")
nums = list(map(int, s.split()))
n = len(nums)
ket_qua = []
for i in range(n):
  dem = 0
  for j in range(i + 1, n):
    if nums[i] > nums[j]:
      dem += 1
  ket_qua.append(dem)
print(ket_qua)  