# Write your code here
data = input().split()
result = {}
for key, value in data.items():
  result.setdefault(key, []).append(value)
print(result)






