nums = list(map(int, input().split()))
positives = 0
negatives = 0
zeros = 0
for i in nums:
  if i > 0:
    positives += 1
  elif i < 0:
    negatives += 1
  else:
    zeros += 1
print(positives)
print(negatives)
print(zeros)    