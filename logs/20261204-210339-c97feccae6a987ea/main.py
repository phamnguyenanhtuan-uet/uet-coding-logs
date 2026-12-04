def is_isomorphic(a: str, b: str) -> bool:
  if len(a) != len(b):
    return false
  for i in range(len(a)):
    if a.index(a[i]) != b.index(b[i]):
      return False
  return True
  
a, b = input().split()
print(is_isomorphic(a, b))