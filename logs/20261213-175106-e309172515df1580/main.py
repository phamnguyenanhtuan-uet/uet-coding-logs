data = list(input().split())
count = {}
for i in data:
  count[i] = count.get(i, 0) + 1
print(count)


