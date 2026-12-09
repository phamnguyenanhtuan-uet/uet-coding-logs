n = list(map(int, input().split()))
counts = {"positives": 0, "negative": 0, "zeros": 0}
for counts in n:
  if n > 0:
    counts[0] + 1
  elif n < 0:
    counts[1] + 1
  else:
    counts[3] + 1
print(counts)
  
