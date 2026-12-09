def read_dict():
  d = {}
  for pair in input().split():
    key, value = pair.split(":")
    d[key] = int(value)
  return d

d1 = read_dict()
d2 = read_dict()

result = {}
for k in sorted(set(d1) | set(d2)):
  result[k] = d1.get(k, 0) + d2.get(k, 0)
print(result)
