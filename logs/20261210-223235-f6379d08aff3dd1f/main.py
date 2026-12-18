data = list(map(int, input().split()))
result = {}
for key in data:
  if key not in result:
    result.append(key)
print(result)