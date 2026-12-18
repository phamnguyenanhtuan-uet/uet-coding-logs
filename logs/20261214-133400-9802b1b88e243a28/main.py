num = list(map(int, input().split()))
count = {}
for i in num:
  count[i] = count.get(i, 0) + 1
 