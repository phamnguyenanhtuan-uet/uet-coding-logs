# Write your code here
data = input().split()
result = {}
for pair in data:
  key, value = pair.split(":")
  if key not in result:
    result[key] = []
  result[key].append(value)
print(result)