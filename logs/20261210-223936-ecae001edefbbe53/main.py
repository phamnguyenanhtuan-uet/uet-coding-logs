data = list(input().split())
result = {}
for key in data:
  if key not in result:
    result[key] = 1
  result[key] += 1
print(result)
