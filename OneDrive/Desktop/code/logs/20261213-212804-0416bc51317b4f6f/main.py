danh_sach = input().split()
ket_qua = {}
for i in danh_sach:
  if i in ket_qua:
    ket_qua[i] += 1
  else:
    ket_qua[i] = 1
print(ket_qua)    