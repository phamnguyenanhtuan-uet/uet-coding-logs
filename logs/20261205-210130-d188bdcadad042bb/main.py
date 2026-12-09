def dict():
  d = {}
  for pair in input().split():
    key, value = pair.split(":")
    d[key] = int(value)
  return d
d1 = dict()
d2 = dict()
for key, value in d2:
  d1[key] = d1.get(key, 0) + value
result = dict(sorted(d1))
print(result)