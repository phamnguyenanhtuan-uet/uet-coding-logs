data = dict(input().split())
k = int(input())
result = {}
for key, value in data.items():
  if value > k:
    result[key]
print(result)
    