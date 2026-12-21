n = int(input())
count = 0
for i in range(2, int(n**0.5) + 1):
  if n % i == 0:
    continue
    count += 1
print(count)
    