def is_perfect_number(x):
  if x <= 1:
    return False
  result = 0
  for i in range(1, x//2 +1):
    if x % i == 0:
      result += i
    return result == x
x = int(input())
print(is_perfect_number(x))
