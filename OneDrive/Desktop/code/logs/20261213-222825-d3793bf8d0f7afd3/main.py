name = input()
sinh_nhat = input()
current_year = int(input())
so_tuoi = current_year - int(sinh_nhat[-4:])
if so_tuoi < 0:
  print("Calculated age is negative("{so_tuoi}"")!")
else:
  print({"name": name, "age": so_tuoi})