n = int(input())
if n < 2:
  return False
count = 0
for i in range(2, int(n**0.5) + 1):
  if n % i == 0:
    return False
  else:
    count += 1
print(count)
    