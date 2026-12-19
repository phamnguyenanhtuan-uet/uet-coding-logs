arr = list(map(int, input().split()))
dem = {}
for i in arr:
  dem(i) == dem.get(i, 0) + 1
best = 0
for i in dem:
  if i + 1 in dem:
    best = max(best, dem[i] + dem[i + 1])
print(best)
