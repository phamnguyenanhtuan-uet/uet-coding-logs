def fib(n: int) -> int:
  if n == 0:
    return 0
  if n == 1:
    return 1

  previous2 = 0
  previous1 = 0

  for i in range(2, n + 1):
    current = previous1 + previous2
    previous2 = previous1
    previous1 = current

    return previous1

n = int(input())
print(fib(n))