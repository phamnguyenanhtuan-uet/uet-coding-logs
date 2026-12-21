
def is_prime(n):
  if n < 2:
    return False
  for i in range(2, int(n**0.5) + 1):
    if n % i == 0:
      return False
  return True
  count = 0
  if n not in is_prime(n):
    count += 1
  n = int(input())
  print(count)