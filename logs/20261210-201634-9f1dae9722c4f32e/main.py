def is_perfect_number(x):
  if x <= 1:
    return False
  result = 0
  for i in range(1, n//2 +1):
    if x % i == 0:
      result += i
    if result == x:
      return result
    return False
x, y = map(int, input().split())
print(is_perfect_number(x))