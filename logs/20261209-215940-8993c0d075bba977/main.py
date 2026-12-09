# Write your code here
items = input().split()
result = {}
for pair in items:
  key, value = pair.split(":")
  if key not in result:
    result[key] = []
  result[key].append(value)
print(result)