data = tuple(map(int,input().split()))
k = int(input())
len = len(data)
if len > 0:
  k %= len
  result = []
  for i in range(k, len):
    result.append(data[i])
  for i in range(0, k):
    result.append(data[i])
  rotate = tuple(result)
else:
  rotate()
print(rotate)