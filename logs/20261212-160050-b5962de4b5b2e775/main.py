n = int(input())
D = {}
for _ in range(n):
  key, value = input().split()
  D[key] = int(value)
k = int(input())
R = {}
for key, value in D.items():
  if value > k:
    R[key] = value
if not R:
  print("EMPTY")
else:
  for key, value in sorted(R.items()):
    print(key, value)