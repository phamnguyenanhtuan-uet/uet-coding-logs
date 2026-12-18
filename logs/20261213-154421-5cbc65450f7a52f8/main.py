# Write your code here
items = input().split()
result = {}
for pair in items:
  key, value = pair.split(":")
  result.setdefault(key, []).append(value)
print(result)






