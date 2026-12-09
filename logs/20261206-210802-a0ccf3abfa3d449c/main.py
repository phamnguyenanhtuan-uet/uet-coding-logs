data = input().split()
result = {}
for i in range(0, len(data) - 1, 2):
  key = data[i]
  value = data[i+1]
  result[key] = value
swapped = {}
for key, value in result.items():
  swapped[value] = key
print(swapped)
  
  
