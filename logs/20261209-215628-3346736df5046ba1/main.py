# Write your code here
items = input().split()
result = {}
for pairs in items:
  key, value = pairs.split(":")
  if key not in result:
    result.append(key)
  print(result)