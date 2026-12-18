def nguyen_to(n):
  if n < 2:
    return False
  if n == 2:
    return False
  for i in range(2, int(n ** 0.5 + 1)):
    if n % i == 0:
      return False
    return True

result = 0
a, b = map(int, input().split())
for x in range(a, b+1):
  if nguyen_to(x):
    result += x
print(result)