data = input().split()
k = int(input())
result = {}
for i in range(0, len(data), 2):
  key = data[i]
  value = int(data[i+1])
  if value > k:
    result[key] = value
print(result)