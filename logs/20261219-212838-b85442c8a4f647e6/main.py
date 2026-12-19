n = map(int, input().split())
k = int(input())
result = 0
digits_n = 0
digits_k = 0
while k // 10 == 0:
  digits_k += 1
  break
  
for i in n:
  while i // 10 == 0:
    digits_n += 1
    break
  if digits_n == digits_k:
    result += i
print(result)