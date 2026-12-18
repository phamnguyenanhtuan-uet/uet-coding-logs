def fib(n: int) -> int:
  if fib(0) == 0:
    return 0
  if fib(1) == 1:
    return 1
previous2 = 0
previous1 = 1

for i in range(2, n+1):
  current = previous1 + previous2
  previous2 = previous1
  previous1 = current
  return previous1

n = int(input())
print(previous1)