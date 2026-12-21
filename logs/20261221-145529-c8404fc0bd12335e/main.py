max_uoc = 0
n = int(input())
for uoc in range(2, int(n**0.5) + 1):
  if n % uoc == 0:
    max_uoc = uoc
print(max_uoc)