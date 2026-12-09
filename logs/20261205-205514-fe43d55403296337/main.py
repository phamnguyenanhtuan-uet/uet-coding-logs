def dict():
  d = {}
  for pair in input().split():
    key, value = pair.split(":")
    d[key] = int(value)
  return d
d1 = dict()
d2 = dict()
