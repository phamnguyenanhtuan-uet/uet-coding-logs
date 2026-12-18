d1 = eval(input())
d2 = eval(input())
result = {}
for d in (d1, d2):
  for key, value in d.items():
    result[key] = result.get(key, 0) + value
print(dict(sorted(result.items())))