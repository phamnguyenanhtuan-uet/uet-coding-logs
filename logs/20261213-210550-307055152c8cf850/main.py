n = int(input())
D = {}
for _ in range(n):
  result = input().split()
  key = result[0]
  value = int(result[1])
  D[key] = value
k = int(input())
R = {}
for key, value in D.items():
  if value > k:
    R[key] = value
if not R:
  print("EMPTY")
else:
  for key, value in sorted(R.items()):
    print(f"{key} {value}")
  