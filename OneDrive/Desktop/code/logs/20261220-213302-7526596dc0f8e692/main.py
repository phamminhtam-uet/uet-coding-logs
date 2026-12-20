a = [int(x) for x in input().split()]
chan = sorted(a[0::2])
a[0::2] = chan
print(*a)