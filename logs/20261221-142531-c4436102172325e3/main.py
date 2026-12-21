def is_prime(x):
  if x < 2:
    return False
  for i in range(2, int(x**0.5) + 1):
    if x % i == 0:
      return False
  return True

n = int(input())
for uoc in range(2, int(n**0.5) + 1):
  if n % uoc == 0:
    if uoc in is_prime(x):
      print(uoc)