n = int(input())
max_uoc = 0
uoc = 0
for i in range(2, int(n**0.5) + 1):
  if n % i == 0:
    uoc = i
  if max_uoc < uoc:
    max_uoc = uoc
print(max_uoc)
    
    