n = list(map(int, input().split()))
counts = {"positives": 0, "negatives": 0, "zeros": 0}
for counts in n:
  if n > 0:
    counts["positives"] + 1
  elif n < 0:
    counts["negatives"] + 1
  else:
    counts["zeros"] + 1
print(counts)
  
