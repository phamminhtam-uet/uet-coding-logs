data = input().split()
dap_an = {data[i + 1]: data[i] for i in range(0, len(data), 2)}
print(dap_an)